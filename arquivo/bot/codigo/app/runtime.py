from __future__ import annotations

from dataclasses import dataclass

from .config import Settings, _csv_ints
from .database import Database


def _optional_int(value: str | None, fallback: int | None) -> int | None:
    if value is None:
        return fallback
    value = value.strip()
    return int(value) if value else None


def _bool(value: str | None, fallback: bool) -> bool:
    if value is None:
        return fallback
    return value.strip().lower() in {"1", "true", "yes", "sim", "on"}


@dataclass(frozen=True)
class RuntimeSettings:
    bot_enabled: bool
    discord_token: str
    discord_guild_id: int | None
    ticket_category_ids: frozenset[int]
    support_role_id: int | None
    staff_role_ids: frozenset[int]
    gemini_api_key: str
    gemini_model: str
    session_retention_days: int
    min_match_score: float
    clarify_match_score: float
    max_articles_per_answer: int
    bot_cooldown_seconds: int


def resolve_runtime_settings(settings: Settings, database: Database) -> RuntimeSettings:
    overrides = database.get_bot_settings()
    return RuntimeSettings(
        bot_enabled=_bool(overrides.get("bot_enabled"), True),
        discord_token=overrides.get("discord_token", settings.discord_token).strip(),
        discord_guild_id=_optional_int(
            overrides.get("discord_guild_id"), settings.discord_guild_id
        ),
        ticket_category_ids=(
            _csv_ints(overrides["ticket_category_ids"])
            if "ticket_category_ids" in overrides
            else settings.ticket_category_ids
        ),
        support_role_id=_optional_int(
            overrides.get("support_role_id"), settings.support_role_id
        ),
        staff_role_ids=(
            _csv_ints(overrides["staff_role_ids"])
            if "staff_role_ids" in overrides
            else settings.staff_role_ids
        ),
        gemini_api_key=overrides.get("gemini_api_key", settings.gemini_api_key).strip(),
        gemini_model=overrides.get("gemini_model", settings.gemini_model).strip(),
        session_retention_days=int(
            overrides.get("session_retention_days", settings.session_retention_days)
        ),
        min_match_score=float(overrides.get("min_match_score", settings.min_match_score)),
        clarify_match_score=float(
            overrides.get("clarify_match_score", settings.clarify_match_score)
        ),
        max_articles_per_answer=int(
            overrides.get("max_articles_per_answer", settings.max_articles_per_answer)
        ),
        bot_cooldown_seconds=int(
            overrides.get("bot_cooldown_seconds", settings.bot_cooldown_seconds)
        ),
    )
