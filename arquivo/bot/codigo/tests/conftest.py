from __future__ import annotations

from pathlib import Path

import pytest

from app.config import Settings


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        root_dir=tmp_path,
        discord_token="",
        discord_guild_id=1,
        ticket_category_ids=frozenset({10}),
        support_role_id=20,
        staff_role_ids=frozenset({21}),
        gemini_api_key="",
        gemini_model="gemini-3.7-flash",
        web_host="127.0.0.1",
        web_port=8787,
        database_path=tmp_path / "test.db",
        backup_dir=tmp_path / "backups",
        session_retention_days=30,
        min_match_score=0.34,
        clarify_match_score=0.20,
        max_articles_per_answer=3,
        bot_cooldown_seconds=8,
    )
