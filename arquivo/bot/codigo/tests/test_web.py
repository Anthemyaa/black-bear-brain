from __future__ import annotations

import re

from fastapi.testclient import TestClient

from app.database import Database
from app.runtime import resolve_runtime_settings
from app.web import create_web_app


def csrf_from(html: str) -> str:
    match = re.search(r'name="csrf_token" value="([^"]+)"', html)
    assert match
    return match.group(1)


def test_open_panel_and_create_article(settings):
    database = Database(settings.database_path)
    database.initialize()
    client = TestClient(create_web_app(settings, database))

    response = client.get("/")
    assert response.status_code == 200
    assert "Base de conhecimento" in response.text

    new_page = client.get("/articles/new")
    created = client.post(
        "/articles/new",
        data={
            "title": "Resposta web",
            "category": "Teste",
            "question_examples": "Pergunta de teste?",
            "keywords": "teste",
            "answer": "Resposta oficial.",
            "source": "Fonte oficial.",
            "status": "draft",
            "csrf_token": csrf_from(new_page.text),
        },
        follow_redirects=True,
    )
    assert created.status_code == 200
    assert "Resposta criada" in created.text
    assert database.list_articles()[0]["title"] == "Resposta web"


def test_settings_and_backup_from_panel(settings):
    database = Database(settings.database_path)
    database.initialize()
    client = TestClient(create_web_app(settings, database))

    settings_page = client.get("/settings")
    assert settings_page.status_code == 200
    assert "Configurações do bot" in settings_page.text

    saved = client.post(
        "/settings",
        data={
            "bot_enabled": "on",
            "discord_guild_id": "100",
            "ticket_category_ids": "200, 201",
            "support_role_id": "300",
            "staff_role_ids": "301,302",
            "discord_token": "token-de-teste",
            "gemini_api_key": "chave-de-teste",
            "gemini_model": "gemini-teste",
            "min_match_score": "0.40",
            "clarify_match_score": "0.20",
            "max_articles_per_answer": "2",
            "bot_cooldown_seconds": "10",
            "session_retention_days": "45",
            "csrf_token": csrf_from(settings_page.text),
        },
        follow_redirects=True,
    )
    assert saved.status_code == 200
    assert "Configurações salvas" in saved.text
    runtime = resolve_runtime_settings(settings, database)
    assert runtime.discord_guild_id == 100
    assert runtime.ticket_category_ids == frozenset({200, 201})
    assert runtime.gemini_api_key == "chave-de-teste"
    assert runtime.bot_cooldown_seconds == 10

    backup = client.post(
        "/maintenance/backup",
        data={"csrf_token": csrf_from(saved.text)},
        follow_redirects=True,
    )
    assert backup.status_code == 200
    assert "Backup criado" in backup.text
    assert list(settings.backup_dir.glob("blackbear-support-*.db"))


def test_audit_history_page_shows_administrative_changes(settings):
    database = Database(settings.database_path)
    database.initialize()
    database.save_article(
        {
            "title": "Artigo auditado",
            "category": "Teste",
            "answer": "Resposta de teste",
            "source": "Fonte de teste",
            "status": "draft",
        },
        "painel-web",
    )
    client = TestClient(create_web_app(settings, database))

    response = client.get("/logs")

    assert response.status_code == 200
    assert "Histórico de alterações" in response.text
    assert "Artigo auditado" not in response.text
    assert "knowledge_article #1" in response.text
    assert "não contém conversas dos tickets" in response.text
