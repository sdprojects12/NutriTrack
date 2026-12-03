"""Apply local recipe catalog updates to an existing NutriTrack database.

Always pass the intended existing database explicitly with ``--db``.
"""
import argparse
import sqlite3
from pathlib import Path

from scripts.init_db import apply_migrations
from scripts.recipe_catalog import seed_recipe_catalog
from scripts.reference_data import RECIPES


def update_database(path: Path) -> None:
    path = path.expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Database file not found: {path}")

    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        apply_migrations(connection)
        with connection:
            seed_recipe_catalog(connection)
    finally:
        connection.close()
    print(f"Updated {path} with {len(RECIPES)} curated local recipes.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, type=Path, help="Existing database to update")
    args = parser.parse_args()
    update_database(args.db)


if __name__ == "__main__":
    main()
