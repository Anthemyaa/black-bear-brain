from __future__ import annotations

import argparse
import sqlite3
from datetime import UTC, datetime, timedelta
from pathlib import Path

from app.config import Settings


def main() -> None:
    parser = argparse.ArgumentParser(description="Cria um backup consistente do SQLite.")
    parser.add_argument("--keep-days", type=int, default=30, help="Dias de backups a manter.")
    args = parser.parse_args()

    settings = Settings.load()
    settings.backup_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(UTC).strftime("%Y%m%d-%H%M%S")
    destination = settings.backup_dir / f"blackbear-support-{timestamp}.db"

    with sqlite3.connect(settings.database_path) as source, sqlite3.connect(destination) as target:
        source.backup(target)

    cutoff = datetime.now(UTC) - timedelta(days=args.keep_days)
    for backup in settings.backup_dir.glob("blackbear-support-*.db"):
        modified = datetime.fromtimestamp(backup.stat().st_mtime, tz=UTC)
        if modified < cutoff:
            backup.unlink()

    print(f"Backup criado: {destination}")


if __name__ == "__main__":
    main()
