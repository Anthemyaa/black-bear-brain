from __future__ import annotations

import argparse
import csv
from pathlib import Path

from app.config import Settings
from app.database import Database


FIELDS = {
    "title",
    "category",
    "question_examples",
    "keywords",
    "answer",
    "source",
    "escalation_notes",
    "clarifying_question",
    "status",
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Importa respostas de um CSV como rascunho por padrão.")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--actor", default="importacao-csv")
    args = parser.parse_args()

    settings = Settings.load()
    database = Database(settings.database_path)
    database.initialize()
    imported = 0

    with args.csv_file.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = {"title", "category", "answer", "source"} - set(reader.fieldnames or [])
        if missing:
            raise SystemExit("Colunas obrigatórias ausentes: " + ", ".join(sorted(missing)))
        for row in reader:
            payload = {field: row.get(field, "") for field in FIELDS}
            payload["status"] = payload["status"] or "draft"
            payload["question_examples"] = payload["question_examples"].replace(" | ", "\n")
            database.save_article(payload, args.actor)
            imported += 1

    print(f"{imported} resposta(s) importada(s).")


if __name__ == "__main__":
    main()
