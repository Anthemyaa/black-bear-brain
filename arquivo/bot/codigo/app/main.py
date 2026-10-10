from __future__ import annotations

import asyncio
import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from .config import Settings
from .database import Database
from .discord_bot import BlackBearSupportBot
from .runtime import resolve_runtime_settings
from .web import create_web_app


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

settings = Settings.load()
database = Database(settings.database_path)
database.initialize()
bot: BlackBearSupportBot | None = None
bot_task: asyncio.Task | None = None


@asynccontextmanager
async def lifespan(_: FastAPI):
    global bot, bot_task
    errors = settings.validate_runtime()
    if errors:
        raise RuntimeError("Configuracao invalida: " + " ".join(errors))
    runtime = resolve_runtime_settings(settings, database)
    if runtime.discord_token:
        bot = BlackBearSupportBot(settings, database)
        bot_task = asyncio.create_task(bot.start(runtime.discord_token), name="discord-bot")
    else:
        logging.warning("DISCORD_TOKEN vazio: painel iniciado sem conexao ao Discord.")
    try:
        yield
    finally:
        if bot:
            await bot.close()
        if bot_task:
            bot_task.cancel()


app = create_web_app(settings, database)
app.router.lifespan_context = lifespan


def run() -> None:
    uvicorn.run(app, host=settings.web_host, port=settings.web_port, proxy_headers=True)


if __name__ == "__main__":
    run()
