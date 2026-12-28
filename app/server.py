from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router

from contextlib import asynccontextmanager
from datetime import datetime, timezone

from apscheduler.schedulers.background import BackgroundScheduler



@asynccontextmanager
async def lifespan(app):
    scheduler.add_job(
        automatic_stagiaires_sync,
        trigger="interval",
        minutes=15,
        id="stagiaires_auto_sync",
        replace_existing=True,
        max_instances=1,
        coalesce=True,
        next_run_time=datetime.now(timezone.utc),
    )

    scheduler.start()

    print("Auto Sync activé : toutes les 15 minutes")

    yield

    scheduler.shutdown(wait=False)
    print("Auto Sync arrêté")

app = FastAPI(
    title="Stage PFE Monitor API",
    description="API de consultation des annonces collectées par Stage PFE Monitor.",
    version="1.0.0",lifespan=lifespan
)


scheduler = BackgroundScheduler(timezone="UTC")


def automatic_stagiaires_sync():
    """Synchronisation automatique de Stagiaires.ma."""

    try:
        # Import local pour éviter les imports circulaires
        from app.api.routes import sync_stagiaires

        result = sync_stagiaires()

        print("========== AUTO SYNC ==========")
        print("Source :", result["source"])
        print("Collectées :", result["collected"])
        print("Insérées :", result["inserted"])
        print("Doublons :", result["duplicates"])
        print("===============================")

    except Exception as error:
        print(f"Erreur Auto Sync : {error}")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {"name": "Stage PFE Monitor API", "docs": "/docs", "health": "/api/v1/health"}
