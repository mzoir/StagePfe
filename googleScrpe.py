
import json
import requests
import feedparser

from urllib.parse import quote_plus
from app.database import (
    init_db,
    save_job,
    get_job_count,
    get_connection,
)
from app.models import Job
from app.services.normalizer import normalize_url, make_hash, current_timestamp
from app.main import enrich_job


def scrape_jobs():
    query = "stagiaire informatique Maroc"
    url = (
        "https://news.google.com/rss/search?q="
        + quote_plus(query)
        + "&hl=fr&gl=MA&ceid=MA:fr"
    )

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30,
    )
    response.raise_for_status()

    feed = feedparser.parse(response.text)
    jobs = []

    for entry in feed.entries:
        title = entry.get("title", "").strip()
        link = entry.get("link", "").strip()

        if not title or not link:
            continue

        url = normalize_url(link)

        jobs.append(Job(
            title=title,
            company="",
            location="Maroc",
            job_type="Stage",
            domain="Informatique",
            description=entry.get("summary", ""),
            url=url,
            source="Google News RSS",
            published_at=entry.get("published", ""),
            first_seen_at=current_timestamp(),
            content_hash=make_hash(title + url),
        ))

    return jobs


def main():
    print("\n=== 1. INITIALISATION POSTGRESQL ===")
    init_db()
    print("Base connectée. Offres actuelles :", get_job_count())

    print("\n=== 2. SCRAPING ===")
    jobs = scrape_jobs()
    print("Résultats RSS :", len(jobs))

    saved = sum(1 for job in jobs if save_job(job))
    print("Nouvelles offres insérées :", saved)
    print("Total PostgreSQL :", get_job_count())

    print("\n=== 3. ANALYSE GROQ ===")
    with get_connection() as conn:
        pending = conn.execute("""
            SELECT title, company, location, description, url
            FROM jobs
            ORDER BY id DESC
            LIMIT 5
        """).fetchall()

    if not pending:
        print("Aucune offre à analyser.")
        return

    for row in pending:
        job = dict(row)
        print("\nAnalyse :", job["title"])

        try:
            result = enrich_job(job)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        except Exception as exc:
            print("Échec de l'analyse :", repr(exc))

    print("\n=== 4. RÉSUMÉ ===")
    print("Offres dans PostgreSQL :", get_job_count())
    print("Pipeline terminé.")


if __name__ == "__main__":
    main()
