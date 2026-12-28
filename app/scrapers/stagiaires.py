
import hashlib
import json
import re
from datetime import datetime, timezone
from html import unescape

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://www.stagiaires.ma"


BASE_URL = "https://www.stagiaires.ma"

SEARCH_URL = f"{BASE_URL}/stage-emploi-maroc"

SEARCH_KEYWORDS = [
    # Informatique générale
    "stage informatique",
    "stage pfe informatique",
    "stage développement informatique",

    # Développement
    "stage développement web",
    "stage développeur",
    "stage développeur web",
    "stage frontend",
    "stage backend",
    "stage full stack",
    "stage javascript",
    "stage react",
    "stage nodejs",
    "stage php",
    "stage java",
    "stage python",

    # Mobile
    "stage développement mobile",
    "stage flutter",
    "stage android",

    # Intelligence artificielle
    "stage intelligence artificielle",
    "stage machine learning",
    "stage deep learning",
    "stage data science",
    "stage data analyst",
    "stage data engineering",
    "stage LLM",
    "stage RAG",
    "stage prompt engineering",

    # Infrastructure et sécurité
    "stage cybersécurité",
    "stage cloud computing",
    "stage DevOps",
    "stage réseaux informatiques",
    "stage systèmes informatiques",

    # Autres domaines IT
    "stage base de données",
    "stage SQL",
    "stage business intelligence",
    "stage ERP",
    "stage automatisation",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8",
}

STAGE_KEYWORDS = [
    "stage",
    "stagiaire",
    "intern",
    "internship",
    "pfe",
    "pré-embauche",
]

TECH_KEYWORDS = [
    "informatique",
    "développement",
    "developer",
    "développeur",
    "software",
    "web",
    "mobile",
    "python",
    "java",
    "javascript",
    "react",
    "flutter",
    "php",
    "backend",
    "frontend",
    "full stack",
    "data",
    "intelligence artificielle",
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "llm",
    "rag",
    "prompt engineering",
    "cloud",
    "cybersecurity",
    "cybersécurité",
]


def clean_html(value):
    """Convertit une description HTML en texte propre."""
    if not value:
        return ""

    soup = BeautifulSoup(str(value), "html.parser")
    text = soup.get_text(" ", strip=True)

    return re.sub(r"\s+", " ", unescape(text)).strip()


def normalize_url(url):
    """Vérifie et normalise les liens des offres."""
    if not url:
        return ""

    url = unescape(str(url).strip())

    if url.startswith("/"):
        url = BASE_URL + url

    if not url.startswith(("http://", "https://")):
        return ""

    if not re.match(
        r"^https?://(www\.)?stagiaires\.ma/stage-emploi-maroc/\d+/?$",
        url,
        re.IGNORECASE,
    ):
        return ""

    return url.rstrip("/")


def extract_company(organization):
    """Extrait le nom de l'entreprise."""
    if isinstance(organization, dict):
        return organization.get("name", "Non précisée")

    if isinstance(organization, str):
        return organization

    return "Non précisée"


def extract_location(location_data):
    """Extrait la localisation depuis JobPosting."""
    if not location_data:
        return "Non précisée"

    if isinstance(location_data, dict):
        location_data = [location_data]

    if isinstance(location_data, list):
        for item in location_data:
            if not isinstance(item, dict):
                continue

            address = item.get("address", {})

            if isinstance(address, str):
                return address

            if isinstance(address, dict):
                parts = [
                    address.get("addressLocality"),
                    address.get("addressRegion"),
                    address.get("addressCountry"),
                ]

                result = ", ".join(
                    str(part) for part in parts if part
                )

                if result:
                    return result

    return "Non précisée"


def collect_job_postings(data):
    """Récupère récursivement les objets JobPosting."""
    results = []

    if isinstance(data, list):
        for item in data:
            results.extend(collect_job_postings(item))

    elif isinstance(data, dict):
        job_type = data.get("@type", [])

        if isinstance(job_type, str):
            job_type = [job_type]

        if "JobPosting" in job_type:
            results.append(data)

        # Support des structures @graph
        if "@graph" in data:
            results.extend(
                collect_job_postings(data["@graph"])
            )

    return results


def extract_json_from_script(script_text):
    """
    Extrait les JobPosting depuis :
    - JSON-LD classique
    - Les chaînes JSON échappées de Next.js
    """
    postings = []

    if not script_text:
        return postings

    # 1. Essayer le JSON directement
    try:
        data = json.loads(script_text)
        postings.extend(collect_job_postings(data))
    except (json.JSONDecodeError, TypeError):
        pass

    # 2. Extraire les chaînes JSON intégrées dans Next.js
    decoder = json.JSONDecoder()

    for match in re.finditer(
        r"\[\s*1\s*,\s*",
        script_text
    ):
        start = match.end()

        try:
            decoded_string, _ = decoder.raw_decode(
                script_text, start
            )
        except json.JSONDecodeError:
            continue

        if not isinstance(decoded_string, str):
            continue

        # Rechercher les objets JSON dans la chaîne décodée
        for object_match in re.finditer(
            r'\{\s*"@context"\s*:',
            decoded_string
        ):
            position = object_match.start()

            try:
                data, _ = decoder.raw_decode(
                    decoded_string, position
                )
                postings.extend(collect_job_postings(data))
            except json.JSONDecodeError:
                continue

    return postings



def is_relevant_offer(title, description):
    title_lower = title.lower()
    description_lower = description.lower()

    # العرض خاصو يكون تدريب حسب العنوان
    stage_keywords = [
        "stage",
        "stagiaire",
        "intern",
        "internship",
        "pfe",
    ]

    if not any(word in title_lower for word in stage_keywords):
        return False

    # المجالات التقنية المقبولة
    tech_keywords = [
        "informatique",
        "intelligence artificielle",
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "data science",
        "data engineering",
        "llm",
        "rag",
        "prompt engineering",
        "développement",
        "developer",
        "développeur",
        "software",
        "python",
        "java",
        "javascript",
        "react",
        "flutter",
        "php",
        "backend",
        "frontend",
        "full stack",
        "cybersécurité",
        "cloud",
        "devops",
    ]

    # الأولوية للعنوان
    if any(word in title_lower for word in tech_keywords):
        return True

    # نقبل وصف العرض إذا كان فيه عدة مؤشرات تقنية
    matches = sum(
        1 for word in tech_keywords
        if word in description_lower
    )

    return matches >= 2


def detect_job_type(title):
    title_lower = title.lower()

    if "pfe" in title_lower:
        return "Stage PFE"

    return "Stage"


def create_content_hash(title, company, description):
    content = f"{title}|{company}|{description}"

    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()


from urllib.parse import urlencode


def scrape_stagiaires():
    """Recherche plusieurs catégories de stages sur Stagiaires.ma."""

    print("Scraping Stagiaires.ma...")

    unique_postings = {}

    for keyword in SEARCH_KEYWORDS:

        print(f"\nRecherche : {keyword}")

        search_url = (
            f"{SEARCH_URL}?{urlencode({'q': keyword})}"
        )

        try:
            response = requests.get(
                search_url,
                headers=HEADERS,
                timeout=30,
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            for script in soup.find_all("script"):
                script_text = (
                    script.string or script.get_text()
                )

                postings = extract_json_from_script(
                    script_text
                )

                for posting in postings:
                    url = normalize_url(
                        posting.get("url")
                    )

                    if url:
                        unique_postings[url] = posting

            print(
                f"Offres uniques collectées : "
                f"{len(unique_postings)}"
            )

        except requests.RequestException as error:
            print(f"Erreur pour '{keyword}' : {error}")

    jobs = []

    for url, posting in unique_postings.items():

        title = clean_html(
            posting.get("title", "")
        )

        description = clean_html(
            posting.get("description", "")
        )

        company = extract_company(
            posting.get("hiringOrganization")
        )

        location = extract_location(
            posting.get("jobLocation")
        )

        if not title or not description:
            continue

        if not is_relevant_offer(title, description):
            continue

        published_at = posting.get("datePosted")

        job = {
            "title": title,
            "company": company,
            "location": location,
            "job_type": detect_job_type(title),
            "domain": "Informatique",
            "description": description,
            "url": url,
            "source": "stagiaires.ma",
            "published_at": str(published_at)
                if published_at else None,
            "first_seen_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "content_hash": create_content_hash(
                title,
                company,
                description,
            ),
        }

        jobs.append(job)

    print("\n========== RÉSULTAT FINAL ==========")
    print("Mots-clés recherchés :", len(SEARCH_KEYWORDS))
    print("Offres uniques :", len(unique_postings))
    print("Offres informatiques retenues :", len(jobs))

    return jobs

