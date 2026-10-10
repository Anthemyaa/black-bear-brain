from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


def _csv_ints(value: str | None) -> frozenset[int]:
    if not value:
        return frozenset()
    return frozenset(int(item.strip()) for item in value.split(",") if item.strip())


@dataclass(frozen=True)
class Settings:
    root_dir: Path
    discord_token: str
    discord_guild_id: int | None
    ticket_category_ids: frozenset[int]
    support_role_id: int | None
    staff_role_ids: frozenset[int]
    gemini_api_key: str
    gemini_model: str
    web_host: str
    web_port: int
    database_path: Path
    backup_dir: Path
    session_retention_days: int
    min_match_score: float
    clarify_match_score: float
    max_articles_per_answer: int
    bot_cooldown_seconds: int

    @classmethod
    def load(cls, root_dir: Path | None = None) -> "Settings":
        root = (root_dir or Path(__file__).resolve().parents[1]).resolve()
        load_dotenv(root / ".env")

        def optional_int(name: str) -> int | None:
            raw = os.getenv(name, "").strip()
            return int(raw) if raw else None

        database_path = Path(os.getenv("DATABASE_PATH", "data/blackbear-support.db"))
        backup_dir = Path(os.getenv("BACKUP_DIR", "backups"))
        if not database_path.is_absolute():
            database_path = root / database_path
        if not backup_dir.is_absolute():
            backup_dir = root / backup_dir

        return cls(
            root_dir=root,
            discord_token=os.getenv("DISCORD_TOKEN", "").strip(),
            discord_guild_id=optional_int("DISCORD_GUILD_ID"),
            ticket_category_ids=_csv_ints(os.getenv("TICKET_CATEGORY_IDS")),
            support_role_id=optional_int("SUPPORT_ROLE_ID"),
            staff_role_ids=_csv_ints(os.getenv("STAFF_ROLE_IDS")),
            gemini_api_key=os.getenv("GEMINI_API_KEY", "").strip(),
            gemini_model=os.getenv("GEMINI_MODEL", "gemini-3.7-flash").strip(),
            web_host=os.getenv("WEB_HOST", "127.0.0.1").strip(),
            web_port=int(os.getenv("WEB_PORT", "8787")),
            database_path=database_path.resolve(),
            backup_dir=backup_dir.resolve(),
            session_retention_days=int(os.getenv("SESSION_RETENTION_DAYS", "30")),
            min_match_score=float(os.getenv("MIN_MATCH_SCORE", "0.34")),
            clarify_match_score=float(os.getenv("CLARIFY_MATCH_SCORE", "0.20")),
            max_articles_per_answer=int(os.getenv("MAX_ARTICLES_PER_ANSWER", "3")),
            bot_cooldown_seconds=int(os.getenv("BOT_COOLDOWN_SECONDS", "8")),
        )

    def validate_runtime(self) -> list[str]:
        errors: list[str] = []
        if self.web_host not in {"127.0.0.1", "localhost"}:
            errors.append("WEB_HOST deve permanecer local; use Tailscale Serve para acesso remoto.")
        return errors
