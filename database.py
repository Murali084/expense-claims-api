import os
from typing import Any

import psycopg

from pathlib import Path

from dotenv import load_dotenv

from psycopg.rows import dict_row


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


def get_connection() -> psycopg.Connection[dict[str, Any]]:

    database_url = os.getenv("DATABASE_URL")

    if not database_url:

        raise RuntimeError(
            "DATABASE_URL is missing in .env"
        )

    connection = psycopg.connect(
        database_url,
        row_factory=dict_row
    )

    return connection