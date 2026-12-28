
import feedparser
from app.config import MAX_RESULTS_PER_FEED
from app.models import Job
from app.services.classifier import classify_job
from app.services.normalizer import (
    clean_text,
    normalize_url,
    make_hash,
    current_timestamp,
)


def fetch_rss(feed):
    """Collect internship and PFE offers from an RSS feed."""
    parsed = feedparser.parse(feed["url"])

    if parsed.bozo and not parsed.entries:
        print(f"[WARN] Unable to read feed: {feed['name']}")
        return []

    jobs = []

    for entry in parsed.entries[:MAX_RESULTS_PER_FEED]:
        title = clean_text(entry.get("title", ""))
        description = clean_text(entry.get("summary", ""))
        url = normalize_url(entry.get("link", ""))

        if not title or not url:
            continue

        classification = classify_job(title, description)

        if classification is None:
            continue

        job = Job(
            title=title,
            company="À vérifier",
            location="Maroc",
            job_type=classification["job_type"],
            domain=classification["domain"],
            description=description,
            url=url,
            source=feed["name"],
            published_at=entry.get("published", ""),
            first_seen_at=current_timestamp(),
            content_hash=make_hash(title),
        )

        jobs.append(job)

    return jobs
