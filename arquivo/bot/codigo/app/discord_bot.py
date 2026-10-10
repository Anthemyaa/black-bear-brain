from __future__ import annotations

import asyncio
import logging
import time
from collections import defaultdict
from typing import Any

import discord

from .config import Settings
from .database import Database
from .gemini_client import GeminiSupportClient
from .privacy import sanitize_for_ai
from .retrieval import rank_articles, reserved_topic, wants_human
from .runtime import RuntimeSettings, resolve_runtime_settings


logger = logging.getLogger(__name__)


def _channel_category_id(channel: Any) -> int | None:
    category_id = getattr(channel, "category_id", None)
    if category_id:
        return int(category_id)
    parent = getattr(channel, "parent", None)
    parent_category_id = getattr(parent, "category_id", None)
    return int(parent_category_id) if parent_category_id else None


class BlackBearSupportBot(discord.Client):
    def __init__(self, settings: Settings, database: Database):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        super().__init__(intents=intents)
        self.settings = settings
        self.database = database
        runtime = resolve_runtime_settings(settings, database)
        self.gemini = GeminiSupportClient(runtime.gemini_api_key, runtime.gemini_model)
        self.gemini_key = runtime.gemini_api_key
        self.gemini_model = runtime.gemini_model
        self.last_message_at: dict[tuple[int, int], float] = defaultdict(float)

    async def on_ready(self) -> None:
        logger.info("Discord conectado como %s", self.user)

    def _in_ticket_scope(self, message: discord.Message, runtime: RuntimeSettings) -> bool:
        if not message.guild or message.author.bot:
            return False
        if runtime.discord_guild_id and message.guild.id != runtime.discord_guild_id:
            return False
        if not runtime.ticket_category_ids:
            return False
        return _channel_category_id(message.channel) in runtime.ticket_category_ids

    @staticmethod
    def _is_staff(member: discord.abc.User, runtime: RuntimeSettings) -> bool:
        roles = getattr(member, "roles", [])
        role_ids = {int(role.id) for role in roles}
        allowed = set(runtime.staff_role_ids)
        if runtime.support_role_id:
            allowed.add(runtime.support_role_id)
        return bool(role_ids & allowed)

    async def on_message(self, message: discord.Message) -> None:
        runtime = await asyncio.to_thread(
            resolve_runtime_settings, self.settings, self.database
        )
        if not runtime.bot_enabled or not self._in_ticket_scope(message, runtime):
            return
        if self._is_staff(message.author, runtime):
            return

        key = (message.channel.id, message.author.id)
        now = time.monotonic()
        if now - self.last_message_at[key] < runtime.bot_cooldown_seconds:
            return
        self.last_message_at[key] = now

        raw_question = message.content.strip()
        if not raw_question:
            return

        sanitized = sanitize_for_ai(raw_question)
        session = await asyncio.to_thread(
            self.database.get_or_create_session,
            str(message.channel.id),
            str(message.author.id),
        )
        if session["state"] == "escalated":
            return

        if wants_human(raw_question):
            await self._escalate(
                message, session, sanitized, "Jogador solicitou atendimento humano.", runtime
            )
            return

        reserved = reserved_topic(raw_question)
        if reserved:
            await self._escalate(
                message,
                session,
                sanitized,
                f"Assunto reservado para a equipe: {reserved}.",
                runtime,
            )
            return

        articles = await asyncio.to_thread(self.database.active_articles)
        matches = rank_articles(sanitized, articles, runtime.max_articles_per_answer)

        if not matches or matches[0].score < runtime.clarify_match_score:
            await self._escalate(
                message,
                session,
                sanitized,
                "Nenhum artigo oficial relacionado foi encontrado.",
                runtime,
            )
            return

        top_article = matches[0].article
        if matches[0].score < runtime.min_match_score:
            clarification = str(top_article.get("clarifying_question", "")).strip()
            if clarification and int(session.get("clarification_count", 0)) < 1:
                await asyncio.to_thread(
                    self.database.mark_clarification,
                    int(session["id"]),
                    str(top_article.get("category", "")),
                )
                await message.reply(clarification, mention_author=False)
                return
            await self._escalate(
                message,
                session,
                sanitized,
                "A correspondencia com a base oficial foi insuficiente.",
                runtime,
            )
            return

        if runtime.gemini_api_key != self.gemini_key or runtime.gemini_model != self.gemini_model:
            self.gemini = GeminiSupportClient(runtime.gemini_api_key, runtime.gemini_model)
            self.gemini_key = runtime.gemini_api_key
            self.gemini_model = runtime.gemini_model

        try:
            answer = await self.gemini.answer(sanitized, matches)
        except Exception:
            logger.exception("Falha ao consultar o Gemini")
            await self._escalate(
                message, session, sanitized, "A IA ficou indisponivel.", runtime
            )
            return

        if answer.should_escalate:
            await self._escalate(
                message,
                session,
                sanitized,
                "As fontes recuperadas nao foram suficientes para responder.",
                runtime,
            )
            return

        await asyncio.to_thread(
            self.database.set_session_state,
            int(session["id"]),
            "answered",
            str(top_article.get("category", "")),
        )
        await self._send_long(message.channel, answer.text)

    async def _escalate(
        self,
        message: discord.Message,
        session: dict[str, Any],
        sanitized_question: str,
        reason: str,
        runtime: RuntimeSettings,
    ) -> None:
        await asyncio.to_thread(
            self.database.add_unresolved,
            int(session["id"]),
            sanitized_question,
            reason,
            session.get("category"),
        )
        summary = f"Pergunta: {sanitized_question}\nMotivo: {reason}"
        await asyncio.to_thread(
            self.database.add_escalation,
            int(session["id"]),
            str(message.channel.id),
            reason,
            summary,
        )
        await asyncio.to_thread(
            self.database.set_session_state,
            int(session["id"]),
            "escalated",
            session.get("category"),
        )
        role_mention = f"<@&{runtime.support_role_id}> " if runtime.support_role_id else ""
        text = (
            f"{role_mention}Vou encaminhar este atendimento para a equipe.\n\n"
            f"**Resumo para o atendente**\n{summary}"
        )
        allowed = discord.AllowedMentions(
            roles=[discord.Object(id=runtime.support_role_id)] if runtime.support_role_id else False,
            users=False,
            everyone=False,
        )
        await message.channel.send(text, allowed_mentions=allowed)

    @staticmethod
    async def _send_long(channel: discord.abc.Messageable, text: str) -> None:
        remaining = text
        while remaining:
            if len(remaining) <= 1900:
                chunk, remaining = remaining, ""
            else:
                split_at = remaining.rfind("\n", 0, 1900)
                if split_at < 500:
                    split_at = 1900
                chunk, remaining = remaining[:split_at], remaining[split_at:].lstrip()
            await channel.send(chunk)
