from __future__ import annotations

from app.database import Database
from app.runtime import resolve_runtime_settings


def article_payload(status: str = "draft") -> dict[str, str]:
    return {
        "title": "Teste de resposta",
        "category": "Teste",
        "question_examples": "Como faço o teste?\nOnde encontro o teste?",
        "keywords": "teste, exemplo",
        "answer": "Esta é a resposta oficial de teste.",
        "source": "Fonte interna de teste",
        "status": status,
    }


def test_article_lifecycle(settings):
    database = Database(settings.database_path)
    database.initialize()
    article_id = database.save_article(article_payload(), "tester")
    assert database.get_article(article_id)["status"] == "draft"

    database.set_article_status(article_id, "active", "tester")
    assert len(database.active_articles()) == 1
    assert database.dashboard_counts()["active_articles"] == 1


def test_escalated_ticket_does_not_open_a_new_session(settings):
    database = Database(settings.database_path)
    database.initialize()
    session = database.get_or_create_session("ticket-1", "player-1")
    database.set_session_state(session["id"], "escalated")

    same_session = database.get_or_create_session("ticket-1", "player-1")
    assert same_session["id"] == session["id"]
    assert same_session["state"] == "escalated"


def test_dashboard_counts_session_outcomes_not_question_reviews(settings):
    database = Database(settings.database_path)
    database.initialize()
    answered = database.get_or_create_session("ticket-answered", "player-1")
    escalated = database.get_or_create_session("ticket-escalated", "player-2")
    database.set_session_state(answered["id"], "answered")
    database.set_session_state(escalated["id"], "escalated")
    database.add_unresolved(None, "Pergunta de teste", "Sem artigo correspondente")

    counts = database.dashboard_counts()

    assert counts["answered_sessions"] == 1
    assert counts["escalated_sessions"] == 1
    assert "resolution_rate" not in counts


def test_dashboard_settings_override_environment(settings):
    database = Database(settings.database_path)
    database.initialize()
    database.save_bot_settings(
        {
            "bot_enabled": "false",
            "ticket_category_ids": "30,40",
            "gemini_model": "modelo-teste",
            "min_match_score": "0.5",
        },
        "tester",
    )

    runtime = resolve_runtime_settings(settings, database)
    assert runtime.bot_enabled is False
    assert runtime.ticket_category_ids == frozenset({30, 40})
    assert runtime.gemini_model == "modelo-teste"
    assert runtime.min_match_score == 0.5
