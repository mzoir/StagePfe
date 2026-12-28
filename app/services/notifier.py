
def notify_job(job):
    """Affiche une nouvelle offre dans le terminal."""
    print("\n[NOUVELLE OFFRE]")
    print(f"Titre      : {job.title}")
    print(f"Entreprise : {job.company}")
    print(f"Type       : {job.job_type}")
    print(f"Domaine    : {job.domain}")
    print(f"Localisation : {job.location}")
    print(f"Lien       : {job.url}")


def notify_jobs(jobs):
    """Affiche plusieurs nouvelles offres."""
    for job in jobs:
        notify_job(job)
