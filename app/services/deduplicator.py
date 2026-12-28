
from app.database import save_job


def add_if_new(job) -> bool:
    """Enregistre l'annonce si elle possède un titre et une URL."""
    if not job.title or not job.url:
        return False

    return save_job(job)
