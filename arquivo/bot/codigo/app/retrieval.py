from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from typing import Any, Iterable


STOP_WORDS = {
    "a", "ao", "aos", "as", "com", "como", "da", "das", "de", "do", "dos",
    "e", "ela", "ele", "em", "eu", "isso", "me", "meu", "minha", "na", "nas",
    "no", "nos", "o", "os", "ou", "para", "por", "que", "se", "sem", "um", "uma",
}

HUMAN_REQUEST_PATTERNS = (
    "quero falar com atendente",
    "quero falar com um atendente",
    "quero um atendente",
    "chamar atendente",
    "falar com humano",
    "atendimento humano",
    "chamar suporte",
)

RESERVED_TOPIC_TERMS = {
    "denuncia", "denunciar", "prova", "banimento", "banido", "advertencia", "recurso",
    "punicao", "reembolso", "estorno", "cobranca", "pagamento duplicado", "conflito",
    "roubo", "golpe", "exploit", "logs", "log do servidor",
}


def normalize(text: str) -> str:
    folded = unicodedata.normalize("NFKD", text.casefold())
    ascii_text = "".join(char for char in folded if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]+", " ", ascii_text).strip()


def tokens(text: str) -> set[str]:
    return {token for token in normalize(text).split() if len(token) > 1 and token not in STOP_WORDS}


def wants_human(text: str) -> bool:
    normalized = normalize(text)
    return any(pattern in normalized for pattern in HUMAN_REQUEST_PATTERNS)


def reserved_topic(text: str) -> str | None:
    normalized = normalize(text)
    for term in sorted(RESERVED_TOPIC_TERMS, key=len, reverse=True):
        if term in normalized:
            return term
    return None


@dataclass(frozen=True)
class Match:
    article: dict[str, Any]
    score: float


def _article_text(article: dict[str, Any]) -> tuple[str, set[str], set[str]]:
    examples_raw = article.get("question_examples") or "[]"
    try:
        examples = json.loads(examples_raw) if isinstance(examples_raw, str) else examples_raw
    except json.JSONDecodeError:
        examples = []
    phrase = " ".join(
        [
            str(article.get("title", "")),
            str(article.get("category", "")),
            str(article.get("keywords", "")),
            *[str(item) for item in examples],
        ]
    )
    keyword_tokens = tokens(str(article.get("keywords", "")))
    return normalize(phrase), tokens(phrase), keyword_tokens


def rank_articles(query: str, articles: Iterable[dict[str, Any]], limit: int = 3) -> list[Match]:
    query_normalized = normalize(query)
    query_tokens = tokens(query)
    if not query_tokens:
        return []

    matches: list[Match] = []
    for article in articles:
        article_normalized, article_tokens, keyword_tokens = _article_text(article)
        intersection = query_tokens & article_tokens
        if not intersection:
            continue
        coverage = len(intersection) / len(query_tokens)
        precision = len(intersection) / max(len(article_tokens), 1)
        keyword_coverage = len(query_tokens & keyword_tokens) / max(len(query_tokens), 1)
        phrase_bonus = 0.22 if query_normalized in article_normalized else 0.0
        title_bonus = 0.12 if tokens(str(article.get("title", ""))) <= query_tokens else 0.0
        score = min(1.0, coverage * 0.62 + precision * 0.08 + keyword_coverage * 0.30 + phrase_bonus + title_bonus)
        matches.append(Match(article=article, score=round(score, 4)))

    return sorted(matches, key=lambda item: (-item.score, str(item.article.get("title", ""))))[:limit]
