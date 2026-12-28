
import os
from pathlib import Path

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "stage_pfe_monitor"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
        row_factory=dict_row,
        connect_timeout=10,
    )


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                title TEXT NOT NULL,
                company TEXT DEFAULT '',
                location TEXT DEFAULT '',
                job_type TEXT DEFAULT '',
                domain TEXT DEFAULT '',
                description TEXT DEFAULT '',
                url TEXT NOT NULL UNIQUE,
                source TEXT DEFAULT '',
                published_at TEXT DEFAULT '',
                first_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
                content_hash TEXT DEFAULT '',
                notified_at TIMESTAMPTZ
            )
        """)


def save_job(job):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO jobs (
                title, company, location, job_type, domain,
                description, url, source, published_at,
                first_seen_at, content_hash
            )
            VALUES (
                %s, %s, %s, %s, %s, %s, %s, %s, %s,
                COALESCE(NULLIF(%s, '')::timestamptz, NOW()), %s
            )
            ON CONFLICT (url) DO NOTHING
            RETURNING id
        """, (
            job.title,
            job.company,
            job.location,
            job.job_type,
            job.domain,
            job.description,
            job.url,
            job.source,
            job.published_at,
            job.first_seen_at,
            job.content_hash,
        ))
        return cursor.fetchone() is not None


def get_job_count():
    with get_connection() as conn:
        row = conn.execute(
            "SELECT COUNT(*) AS total FROM jobs"
        ).fetchone()
        return row["total"]


def get_recent_jobs(limit=20):
    with get_connection() as conn:
        return conn.execute("""
            SELECT title, company, location, url, source,
                   published_at, first_seen_at
            FROM jobs
            ORDER BY id DESC
            LIMIT %s
        """, (limit,)).fetchall()
