import json

from app.retrieval import rank_articles, reserved_topic, wants_human


def test_relevant_article_ranks_first():
    articles = [
        {
            "id": 1,
            "title": "Veículos",
            "category": "Veículos",
            "keywords": "carro garagem veículo",
            "question_examples": json.dumps(["Onde guardo meu carro?"]),
        },
        {
            "id": 2,
            "title": "Construção",
            "category": "Construção",
            "keywords": "base parede construção",
            "question_examples": json.dumps(["Como construir uma parede?"]),
        },
    ]
    matches = rank_articles("onde fica a garagem do carro", articles)
    assert matches[0].article["id"] == 1


def test_human_and_reserved_topics_are_detected():
    assert wants_human("Quero falar com um atendente")
    assert reserved_topic("Preciso recorrer de um banimento") == "banimento"
