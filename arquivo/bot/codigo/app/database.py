from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any, Iterator


SCHEMA = """
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;
PRAGMA busy_timeout = 5000;

CREATE TABLE IF NOT EXISTS knowledge_articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    question_examples TEXT NOT NULL DEFAULT '[]',
    keywords TEXT NOT NULL DEFAULT '',
    answer TEXT NOT NULL,
    source TEXT NOT NULL,
    escalation_notes TEXT NOT NULL DEFAULT '',
    clarifying_question TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'active', 'inactive')),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    reviewed_at TEXT,
    reviewed_by TEXT
);

CREATE TABLE IF NOT EXISTS support_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id TEXT NOT NULL,
    player_id TEXT NOT NULL,
    category TEXT,
    state TEXT NOT NULL DEFAULT 'open' CHECK (state IN ('open', 'waiting_clarification', 'answered', 'escalated', 'closed')),
    clarification_count INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    closed_at TEXT
);

DROP INDEX IF EXISTS idx_support_sessions_open_ticket;
CREATE UNIQUE INDEX idx_support_sessions_open_ticket
ON support_sessions(ticket_id)
WHERE state IN ('open', 'waiting_clarification', 'answered', 'escalated');

CREATE TABLE IF NOT EXISTS escalations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER REFERENCES support_sessions(id) ON DELETE SET NULL,
    ticket_id TEXT NOT NULL,
    reason TEXT NOT NULL,
    summary TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'claimed', 'closed')),
    responsible TEXT,
    created_at TEXT NOT NULL,
    closed_at TEXT
);

CREATE TABLE IF NOT EXISTS unresolved_questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER REFERENCES support_sessions(id) ON DELETE SET NULL,
    sanitized_question TEXT NOT NULL,
    reason TEXT NOT NULL,
    category TEXT,
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'reviewed', 'converted', 'ignored')),
    article_created_id INTEGER REFERENCES knowledge_articles(id) ON DELETE SET NULL,
    created_at TEXT NOT NULL,
    reviewed_at TEXT,
    reviewed_by TEXT
);

CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    actor TEXT NOT NULL,
    action TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id TEXT,
    details TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bot_settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    is_secret INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL,
    updated_by TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_articles_status_category
ON knowledge_articles(status, category);

CREATE INDEX IF NOT EXISTS idx_unresolved_status_created
ON unresolved_questions(status, created_at DESC);
"""


def utc_now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


class Database:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path, timeout=5)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA busy_timeout = 5000")
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def initialize(self) -> None:
        with self.connect() as connection:
            connection.executescript(SCHEMA)

    def healthcheck(self) -> bool:
        with self.connect() as connection:
            return connection.execute("SELECT 1").fetchone()[0] == 1

    def list_articles(self, status: str | None = None) -> list[dict[str, Any]]:
        query = "SELECT * FROM knowledge_articles"
        params: list[Any] = []
        if status:
            query += " WHERE status = ?"
            params.append(status)
        query += " ORDER BY category COLLATE NOCASE, title COLLATE NOCASE"
        with self.connect() as connection:
            return [dict(row) for row in connection.execute(query, params).fetchall()]

    def get_article(self, article_id: int) -> dict[str, Any] | None:
        with self.connect() as connection:
            row = connection.execute(
                "SELECT * FROM knowledge_articles WHERE id = ?", (article_id,)
            ).fetchone()
            return dict(row) if row else None

    def save_article(self, payload: dict[str, Any], actor: str, article_id: int | None = None) -> int:
        now = utc_now()
        examples = payload.get("question_examples", [])
        if isinstance(examples, str):
            examples = [line.strip() for line in examples.splitlines() if line.strip()]
        values = {
            "title": str(payload["title"]).strip(),
            "category": str(payload["category"]).strip(),
            "question_examples": json.dumps(examples, ensure_ascii=False),
            "keywords": str(payload.get("keywords", "")).strip(),
            "answer": str(payload["answer"]).strip(),
            "source": str(payload["source"]).strip(),
            "escalation_notes": str(payload.get("escalation_notes", "")).strip(),
            "clarifying_question": str(payload.get("clarifying_question", "")).strip(),
            "status": str(payload.get("status", "draft")).strip(),
            "reviewed_by": actor if payload.get("status") == "active" else None,
            "reviewed_at": now if payload.get("status") == "active" else None,
            "updated_at": now,
        }
        if not values["title"] or not values["category"] or not values["answer"] or not values["source"]:
            raise ValueError("Titulo, categoria, resposta e fonte sao obrigatorios.")
        if values["status"] not in {"draft", "active", "inactive"}:
            raise ValueError("Status invalido.")

        with self.connect() as connection:
            if article_id is None:
                cursor = connection.execute(
                    """
                    INSERT INTO knowledge_articles
                    (title, category, question_examples, keywords, answer, source,
                     escalation_notes, clarifying_question, status, created_at,
                     updated_at, reviewed_at, reviewed_by)
                    VALUES (:title, :category, :question_examples, :keywords, :answer,
                            :source, :escalation_notes, :clarifying_question, :status,
                            :updated_at, :updated_at, :reviewed_at, :reviewed_by)
                    """,
                    values,
                )
                article_id = int(cursor.lastrowid)
                action = "create"
            else:
                connection.execute(
                    """
                    UPDATE knowledge_articles SET
                        title=:title, category=:category,
                        question_examples=:question_examples, keywords=:keywords,
                        answer=:answer, source=:source,
                        escalation_notes=:escalation_notes,
                        clarifying_question=:clarifying_question, status=:status,
                        updated_at=:updated_at,
                        reviewed_at=:reviewed_at, reviewed_by=:reviewed_by
                    WHERE id=:id
                    """,
                    {**values, "id": article_id},
                )
                action = "update"
            self._audit(connection, actor, action, "knowledge_article", str(article_id), {"status": values["status"]})
        return article_id

    def set_article_status(self, article_id: int, status: str, actor: str) -> None:
        if status not in {"draft", "active", "inactive"}:
            raise ValueError("Status invalido.")
        now = utc_now()
        with self.connect() as connection:
            connection.execute(
                """
                UPDATE knowledge_articles
                SET status=?, updated_at=?, reviewed_at=?, reviewed_by=?
                WHERE id=?
                """,
                (status, now, now if status == "active" else None, actor if status == "active" else None, article_id),
            )
            self._audit(connection, actor, "status", "knowledge_article", str(article_id), {"status": status})

    def active_articles(self) -> list[dict[str, Any]]:
        return self.list_articles(status="active")

    def get_or_create_session(self, ticket_id: str, player_id: str) -> dict[str, Any]:
        now = utc_now()
        with self.connect() as connection:
            row = connection.execute(
                """
                SELECT * FROM support_sessions
                WHERE ticket_id=? AND state IN ('open','waiting_clarification','answered','escalated')
                ORDER BY id DESC LIMIT 1
                """,
                (ticket_id,),
            ).fetchone()
            if row:
                return dict(row)
            cursor = connection.execute(
                """
                INSERT INTO support_sessions
                (ticket_id, player_id, state, created_at, updated_at)
                VALUES (?, ?, 'open', ?, ?)
                """,
                (ticket_id, player_id, now, now),
            )
            return dict(connection.execute("SELECT * FROM support_sessions WHERE id=?", (cursor.lastrowid,)).fetchone())

    def set_session_state(self, session_id: int, state: str, category: str | None = None) -> None:
        now = utc_now()
        with self.connect() as connection:
            connection.execute(
                """
                UPDATE support_sessions
                SET state=?, category=COALESCE(?, category), updated_at=?,
                    closed_at=CASE WHEN ?='closed' THEN ? ELSE closed_at END
                WHERE id=?
                """,
                (state, category, now, state, now, session_id),
            )

    def mark_clarification(self, session_id: int, category: str | None = None) -> None:
        with self.connect() as connection:
            connection.execute(
                """
                UPDATE support_sessions
                SET state='waiting_clarification',
                    clarification_count=clarification_count+1,
                    category=COALESCE(?, category), updated_at=?
                WHERE id=?
                """,
                (category, utc_now(), session_id),
            )

    def add_unresolved(self, session_id: int | None, question: str, reason: str, category: str | None = None) -> int:
        with self.connect() as connection:
            cursor = connection.execute(
                """
                INSERT INTO unresolved_questions
                (session_id, sanitized_question, reason, category, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (session_id, question, reason, category, utc_now()),
            )
            return int(cursor.lastrowid)

    def list_unresolved(self, status: str = "pending") -> list[dict[str, Any]]:
        with self.connect() as connection:
            return [
                dict(row)
                for row in connection.execute(
                    "SELECT * FROM unresolved_questions WHERE status=? ORDER BY created_at DESC",
                    (status,),
                ).fetchall()
            ]

    def review_unresolved(self, item_id: int, status: str, actor: str) -> None:
        if status not in {"reviewed", "converted", "ignored"}:
            raise ValueError("Status invalido.")
        now = utc_now()
        with self.connect() as connection:
            connection.execute(
                """
                UPDATE unresolved_questions
                SET status=?, reviewed_at=?, reviewed_by=? WHERE id=?
                """,
                (status, now, actor, item_id),
            )
            self._audit(connection, actor, "review", "unresolved_question", str(item_id), {"status": status})

    def list_audit_logs(self, limit: int = 100) -> list[dict[str, Any]]:
        safe_limit = max(1, min(int(limit), 200))
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT * FROM audit_log ORDER BY id DESC LIMIT ?", (safe_limit,)
            ).fetchall()

        entries: list[dict[str, Any]] = []
        sensitive_markers = ("token", "secret", "password", "api_key", "credential")
        for row in rows:
            entry = dict(row)
            try:
                details = json.loads(entry["details"])
            except (TypeError, json.JSONDecodeError):
                details = {}
            if not isinstance(details, dict):
                details = {"registro": details}
            entry["details"] = {
                str(key): (
                    "[oculto]"
                    if any(marker in str(key).casefold() for marker in sensitive_markers)
                    else value
                )
                for key, value in details.items()
            }
            entries.append(entry)
        return entries

    def add_escalation(self, session_id: int | None, ticket_id: str, reason: str, summary: str) -> int:
        with self.connect() as connection:
            cursor = connection.execute(
                """
                INSERT INTO escalations
                (session_id, ticket_id, reason, summary, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (session_id, ticket_id, reason, summary, utc_now()),
            )
            return int(cursor.lastrowid)

    def dashboard_counts(self) -> dict[str, int]:
        with self.connect() as connection:
            pending_questions = connection.execute(
                "SELECT count(*) FROM unresolved_questions WHERE status='pending'"
            ).fetchone()[0]
            return {
                "active_articles": connection.execute("SELECT count(*) FROM knowledge_articles WHERE status='active'").fetchone()[0],
                "draft_articles": connection.execute("SELECT count(*) FROM knowledge_articles WHERE status='draft'").fetchone()[0],
                "pending_questions": pending_questions,
                "open_escalations": connection.execute("SELECT count(*) FROM escalations WHERE status='open'").fetchone()[0],
                "answered_sessions": connection.execute(
                    "SELECT count(*) FROM support_sessions WHERE state='answered'"
                ).fetchone()[0],
                "escalated_sessions": connection.execute(
                    "SELECT count(*) FROM support_sessions WHERE state='escalated'"
                ).fetchone()[0],
            }

    def get_bot_settings(self) -> dict[str, str]:
        with self.connect() as connection:
            return {
                str(row["key"]): str(row["value"])
                for row in connection.execute("SELECT key, value FROM bot_settings").fetchall()
            }

    def save_bot_settings(
        self,
        values: dict[str, str],
        actor: str,
        secret_keys: set[str] | None = None,
    ) -> None:
        secrets = secret_keys or set()
        now = utc_now()
        with self.connect() as connection:
            for key, value in values.items():
                connection.execute(
                    """
                    INSERT INTO bot_settings(key, value, is_secret, updated_at, updated_by)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT(key) DO UPDATE SET
                        value=excluded.value,
                        is_secret=excluded.is_secret,
                        updated_at=excluded.updated_at,
                        updated_by=excluded.updated_by
                    """,
                    (key, str(value), int(key in secrets), now, actor),
                )
            self._audit(
                connection,
                actor,
                "update",
                "bot_settings",
                None,
                {"keys": sorted(values)},
            )

    def delete_bot_settings(self, keys: set[str], actor: str) -> None:
        if not keys:
            return
        placeholders = ",".join("?" for _ in keys)
        ordered_keys = sorted(keys)
        with self.connect() as connection:
            connection.execute(
                f"DELETE FROM bot_settings WHERE key IN ({placeholders})",
                ordered_keys,
            )
            self._audit(
                connection,
                actor,
                "delete",
                "bot_settings",
                None,
                {"keys": ordered_keys},
            )

    def cleanup_sessions(self, retention_days: int) -> int:
        cutoff = (datetime.now(UTC) - timedelta(days=retention_days)).replace(microsecond=0).isoformat()
        with self.connect() as connection:
            cursor = connection.execute(
                "DELETE FROM support_sessions WHERE updated_at < ? AND state IN ('answered','escalated','closed')",
                (cutoff,),
            )
            return cursor.rowcount

    def create_backup(self, destination_dir: Path) -> Path:
        destination_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(UTC).strftime("%Y%m%d-%H%M%S")
        destination = destination_dir / f"blackbear-support-{timestamp}.db"
        with sqlite3.connect(self.path) as source, sqlite3.connect(destination) as target:
            source.backup(target)
        return destination

    @staticmethod
    def _audit(
        connection: sqlite3.Connection,
        actor: str,
        action: str,
        entity_type: str,
        entity_id: str | None,
        details: dict[str, Any],
    ) -> None:
        connection.execute(
            """
            INSERT INTO audit_log(actor, action, entity_type, entity_id, details, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (actor, action, entity_type, entity_id, json.dumps(details, ensure_ascii=False), utc_now()),
        )
