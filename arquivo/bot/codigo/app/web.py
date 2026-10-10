from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .config import Settings
from .database import Database
from .runtime import resolve_runtime_settings
from .security import csrf_matches, new_csrf_token


def create_web_app(settings: Settings, database: Database) -> FastAPI:
    app = FastAPI(title="Black Bear Support Admin", docs_url=None, redoc_url=None)

    base_dir = Path(__file__).resolve().parent
    templates = Jinja2Templates(directory=base_dir / "templates")

    def format_date_pt(value: str) -> str:
        months = (
            "jan.", "fev.", "mar.", "abr.", "mai.", "jun.",
            "jul.", "ago.", "set.", "out.", "nov.", "dez.",
        )
        try:
            parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        except (TypeError, ValueError):
            return str(value)
        return f"{parsed.day} de {months[parsed.month - 1]} de {parsed.year}"

    templates.env.filters["date_pt"] = format_date_pt
    app.mount("/static", StaticFiles(directory=base_dir / "static"), name="static")
    csrf_token = new_csrf_token()

    def render(request: Request, template: str, **context):
        runtime = resolve_runtime_settings(settings, database)
        return templates.TemplateResponse(
            request=request,
            name=template,
            context={
                "csrf_token": csrf_token,
                "bot_enabled": runtime.bot_enabled,
                **context,
            },
        )

    def article_for_form(article):
        if article is None:
            return None
        prepared = dict(article)
        raw_examples = prepared.get("question_examples", "")
        if isinstance(raw_examples, str):
            try:
                prepared["question_examples"] = "\n".join(json.loads(raw_examples))
            except (json.JSONDecodeError, TypeError):
                pass
        return prepared

    def require_csrf(token: str):
        if not csrf_matches(csrf_token, token):
            return RedirectResponse("/?error=" + quote("Sessao invalida. Atualize a pagina e tente novamente."), status_code=303)
        return None

    @app.get("/health")
    async def health():
        return {"status": "ok", "database": database.healthcheck()}

    @app.get("/", response_class=HTMLResponse)
    async def dashboard(request: Request):
        unresolved_items = database.list_unresolved()
        return render(
            request,
            "dashboard.html",
            counts=database.dashboard_counts(),
            articles=database.list_articles(),
            recent_unresolved=unresolved_items[0] if unresolved_items else None,
            message=request.query_params.get("message"),
            error=request.query_params.get("error"),
        )

    @app.get("/articles/new", response_class=HTMLResponse)
    async def new_article(request: Request, question: str = ""):
        article = {"question_examples": question} if question else None
        return render(request, "article_form.html", article=article, error=None)

    @app.post("/articles/new")
    async def create_article(
        request: Request,
        title: str = Form(...),
        category: str = Form(...),
        question_examples: str = Form(""),
        keywords: str = Form(""),
        answer: str = Form(...),
        source: str = Form(...),
        escalation_notes: str = Form(""),
        clarifying_question: str = Form(""),
        status: str = Form("draft"),
        csrf_token: str = Form(...),
    ):
        denied = require_csrf(csrf_token)
        if denied:
            return denied
        payload = locals().copy()
        try:
            article_id = database.save_article(payload, "painel-web")
        except ValueError as exc:
            return render(request, "article_form.html", article=payload, error=str(exc))
        return RedirectResponse(f"/articles/{article_id}/edit?message=" + quote("Resposta criada."), status_code=303)

    @app.get("/articles/{article_id}/edit", response_class=HTMLResponse)
    async def edit_article(request: Request, article_id: int):
        article = database.get_article(article_id)
        if not article:
            return RedirectResponse("/?error=" + quote("Resposta nao encontrada."), status_code=303)
        return render(
            request,
            "article_form.html",
            article=article_for_form(article),
            message=request.query_params.get("message"),
            error=None,
        )

    @app.post("/articles/{article_id}/edit")
    async def update_article(
        request: Request,
        article_id: int,
        title: str = Form(...),
        category: str = Form(...),
        question_examples: str = Form(""),
        keywords: str = Form(""),
        answer: str = Form(...),
        source: str = Form(...),
        escalation_notes: str = Form(""),
        clarifying_question: str = Form(""),
        status: str = Form("draft"),
        csrf_token: str = Form(...),
    ):
        denied = require_csrf(csrf_token)
        if denied:
            return denied
        payload = locals().copy()
        try:
            database.save_article(payload, "painel-web", article_id=article_id)
        except ValueError as exc:
            payload["id"] = article_id
            return render(request, "article_form.html", article=payload, error=str(exc))
        return RedirectResponse(f"/articles/{article_id}/edit?message=" + quote("Alteracoes salvas."), status_code=303)

    @app.post("/articles/{article_id}/status")
    async def change_article_status(
        request: Request,
        article_id: int,
        status: str = Form(...),
        csrf_token: str = Form(...),
    ):
        denied = require_csrf(csrf_token)
        if denied:
            return denied
        database.set_article_status(article_id, status, "painel-web")
        return RedirectResponse("/?message=" + quote("Status atualizado."), status_code=303)

    @app.get("/unresolved", response_class=HTMLResponse)
    async def unresolved(request: Request):
        return render(request, "unresolved.html", items=database.list_unresolved())

    @app.get("/logs", response_class=HTMLResponse)
    async def audit_logs(request: Request):
        return render(request, "logs.html", entries=database.list_audit_logs())

    @app.post("/unresolved/{item_id}/review")
    async def review_unresolved(
        request: Request,
        item_id: int,
        status: str = Form(...),
        csrf_token: str = Form(...),
    ):
        denied = require_csrf(csrf_token)
        if denied:
            return denied
        database.review_unresolved(item_id, status, "painel-web")
        return RedirectResponse("/unresolved", status_code=303)

    @app.get("/settings", response_class=HTMLResponse)
    async def settings_page(request: Request):
        runtime = resolve_runtime_settings(settings, database)
        return render(
            request,
            "settings.html",
            config=runtime,
            discord_token_configured=bool(runtime.discord_token),
            gemini_key_configured=bool(runtime.gemini_api_key),
            message=request.query_params.get("message"),
            error=request.query_params.get("error"),
        )

    @app.post("/settings")
    async def update_settings(
        request: Request,
        bot_enabled: str | None = Form(None),
        discord_guild_id: str = Form(""),
        ticket_category_ids: str = Form(""),
        support_role_id: str = Form(""),
        staff_role_ids: str = Form(""),
        discord_token: str = Form(""),
        remove_discord_token: str | None = Form(None),
        gemini_api_key: str = Form(""),
        remove_gemini_api_key: str | None = Form(None),
        gemini_model: str = Form(...),
        min_match_score: float = Form(...),
        clarify_match_score: float = Form(...),
        max_articles_per_answer: int = Form(...),
        bot_cooldown_seconds: int = Form(...),
        session_retention_days: int = Form(...),
        csrf_token: str = Form(...),
    ):
        denied = require_csrf(csrf_token)
        if denied:
            return denied

        try:
            id_fields = {
                "discord_guild_id": discord_guild_id,
                "support_role_id": support_role_id,
            }
            for label, value in id_fields.items():
                if value.strip() and not value.strip().isdigit():
                    raise ValueError(f"{label} deve conter somente números.")
            for label, value in {
                "ticket_category_ids": ticket_category_ids,
                "staff_role_ids": staff_role_ids,
            }.items():
                parts = [item.strip() for item in value.split(",") if item.strip()]
                if any(not item.isdigit() for item in parts):
                    raise ValueError(f"{label} deve conter IDs numéricos separados por vírgula.")
            if not 0 <= clarify_match_score <= min_match_score <= 1:
                raise ValueError(
                    "Os limites devem ficar entre 0 e 1, e o limite de esclarecimento não pode superar o de resposta."
                )
            if not 1 <= max_articles_per_answer <= 5:
                raise ValueError("A quantidade de artigos deve ficar entre 1 e 5.")
            if not 0 <= bot_cooldown_seconds <= 300:
                raise ValueError("O intervalo deve ficar entre 0 e 300 segundos.")
            if not 1 <= session_retention_days <= 3650:
                raise ValueError("A retenção deve ficar entre 1 e 3650 dias.")
            if not gemini_model.strip():
                raise ValueError("O modelo do Gemini é obrigatório.")
        except ValueError as exc:
            return RedirectResponse(
                "/settings?error=" + quote(str(exc)), status_code=303
            )

        values = {
            "bot_enabled": "true" if bot_enabled else "false",
            "discord_guild_id": discord_guild_id.strip(),
            "ticket_category_ids": ",".join(
                item.strip() for item in ticket_category_ids.split(",") if item.strip()
            ),
            "support_role_id": support_role_id.strip(),
            "staff_role_ids": ",".join(
                item.strip() for item in staff_role_ids.split(",") if item.strip()
            ),
            "gemini_model": gemini_model.strip(),
            "min_match_score": str(min_match_score),
            "clarify_match_score": str(clarify_match_score),
            "max_articles_per_answer": str(max_articles_per_answer),
            "bot_cooldown_seconds": str(bot_cooldown_seconds),
            "session_retention_days": str(session_retention_days),
        }
        secret_keys: set[str] = set()
        if discord_token.strip():
            values["discord_token"] = discord_token.strip()
            secret_keys.add("discord_token")
        if gemini_api_key.strip():
            values["gemini_api_key"] = gemini_api_key.strip()
            secret_keys.add("gemini_api_key")
        if remove_discord_token:
            values["discord_token"] = ""
            secret_keys.add("discord_token")
        if remove_gemini_api_key:
            values["gemini_api_key"] = ""
            secret_keys.add("gemini_api_key")

        database.save_bot_settings(values, "painel-web", secret_keys)

        note = "Configurações salvas."
        if discord_token.strip() or remove_discord_token:
            note += " Reinicie o serviço para aplicar a alteração do token do Discord."
        return RedirectResponse("/settings?message=" + quote(note), status_code=303)

    @app.post("/maintenance/backup")
    async def create_backup(request: Request, csrf_token: str = Form(...)):
        denied = require_csrf(csrf_token)
        if denied:
            return denied
        backup = database.create_backup(settings.backup_dir)
        return RedirectResponse(
            "/settings?message=" + quote(f"Backup criado: {backup.name}"),
            status_code=303,
        )

    return app
