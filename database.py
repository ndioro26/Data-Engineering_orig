"""PostgreSQL helpers for storing search terms."""
import os

import psycopg2

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "my_custom_bot"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "postgres"),
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def init_db():
    """Create the searches table if it doesn't exist."""
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS searches (
                id          SERIAL PRIMARY KEY,
                term        TEXT        NOT NULL,
                search_type VARCHAR(20) NOT NULL,
                created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
            );
            """
        )


def save_search(term, search_type):
    """Insert a search term and return its new id."""
    with get_connection() as conn, conn.cursor() as cur:

        cur.execute(
            "INSERT INTO searches (term, search_type) VALUES (%s, %s) RETURNING id;",
            (term, search_type),
        )
        return cur.fetchone()[0]


def get_recent_searches(limit=20):
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT id, term, search_type, created_at FROM searches "
            "ORDER BY created_at DESC LIMIT %s;",
            (limit,),
        )
        return [
            {"id": r[0], "term": r[1], "search_type": r[2], "created_at": r[3].isoformat()}
            for r in cur.fetchall()
        ]
