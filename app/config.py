from urllib.parse import quote_plus

PROJECT_NAME = "Stage PFE Monitor"

DATABASE_PATH = "data/jobs.db"

SEARCH_QUERIES = [
    '"stage PFE" informatique Maroc',
    '"offre de stage" développeur Maroc',
    '"stage fin études" informatique Maroc',
    'stage Python Maroc',
    'stage Laravel Maroc',
    'stage intelligence artificielle Maroc',
    'stage machine learning Maroc',
    'stage data science Maroc',
    'stage développement web Casablanca',
    'stage informatique Rabat',
]

def build_feed_url(query: str) -> str:
    return (
        "https://news.google.com/rss/search?q="
        + quote_plus(query)
        + "&hl=fr&gl=MA&ceid=MA:fr"
    )

RSS_FEEDS = [
    {
        "name": f"Google News - {query}",
        "url": build_feed_url(query),
    }
    for query in SEARCH_QUERIES
]

KEYWORDS = [
    "stage", "pfe", "fin d'études", "fin d etudes",
    "stagiaire", "internship", "pré-embauche",
    "pre-embauche",
]

DOMAINS = [
    "informatique", "développeur", "developer",
    "python", "laravel", "full stack", "full-stack",
    "intelligence artificielle", "machine learning",
    "data science", "data scientist", "deep learning",
    "software engineer", "web developer",
]

MAX_RESULTS_PER_FEED = 30