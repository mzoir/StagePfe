
from playwright.sync_api import sync_playwright
from urllib.parse import urljoin, urlparse, parse_qs, urlencode
from datetime import datetime, timezone
import hashlib
import re


BASE_URL = "https://ma.indeed.com/jobs"

SEARCH_KEYWORDS = [
    "CDI développeur full stack Maroc",
    "CDD développeur full stack Maroc",
    "CDI développeur IA Maroc",
    "CDD développeur IA Maroc",
    "CDI développeur intelligence artificielle Maroc",
    "CDD développeur intelligence artificielle Maroc",
]


def detect_job_type(title, description=""):
    text = f"{title} {description}".lower()

    if re.search(r"\bcdi\b", text):
        return "CDI"

    if re.search(r"\bcdd\b", text):
        return "CDD"

    return "Autre"


def detect_domain(title, description=""):
    text = f"{title} {description}".lower()

    ai_keywords = [
        "intelligence artificielle",
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "llm",
        "rag",
        "data science",
        "développeur ia",
        "ai engineer",
    ]

    if any(keyword in text for keyword in ai_keywords):
        return "Intelligence Artificielle"

    return "Développement Full Stack"


def scrape_indeed():

    jobs = []
    seen_urls = set()

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        context = browser.new_context(
            locale="fr-FR",
            viewport={"width": 1366, "height": 768}
        )

        page = context.new_page()

        try:
            for keyword in SEARCH_KEYWORDS:

                print(f"\nRecherche Indeed : {keyword}")

                search_url = (
                    f"{BASE_URL}?"
                    + urlencode({
                        "q": keyword,
                        "l": "Maroc"
                    })
                )

                response = page.goto(
                    search_url,
                    wait_until="domcontentloaded",
                    timeout=60000
                )

                status = response.status if response else 0

                print("HTTP:", status)

                if status != 200:
                    print("Accès indisponible pour cette recherche.")
                    continue

                page.wait_for_timeout(4000)

                cards = page.locator("div.job_seen_beacon")

                print("Cartes détectées:", cards.count())

                for i in range(cards.count()):

                    card = cards.nth(i)

                    title_link = card.locator("a.jcs-JobTitle")

                    if title_link.count() == 0:
                        continue

                    title = (
                        title_link.first.get_attribute("aria-label")
                        or title_link.first.inner_text()
                    ).strip()

                    href = title_link.first.get_attribute("href")

                    if not title or not href:
                        continue

                    full_url = urljoin(
                        "https://ma.indeed.com",
                        href
                    )

                    job_key = parse_qs(
                        urlparse(full_url).query
                    ).get("jk", [None])[0]

                    if job_key:
                        full_url = (
                            "https://ma.indeed.com/viewjob?jk="
                            + job_key
                        )

                    if full_url in seen_urls:
                        continue

                    company_el = card.locator(
                        "[data-testid='company-name']"
                    )

                    company = (
                        company_el.first.inner_text().strip()
                        if company_el.count()
                        else "Non précisée"
                    )

                    location_el = card.locator(
                        "[data-testid='text-location']"
                    )

                    location = (
                        location_el.first.inner_text().strip()
                        if location_el.count()
                        else "Maroc"
                    )

                    description_el = card.locator(".job-snippet")

                    description = (
                        description_el.first.inner_text().strip()
                        if description_el.count()
                        else ""
                    )

                    job_type = detect_job_type(
                        title,
                        description
                    )

                    # Garder uniquement les offres CDI et CDD
                    if job_type not in ("CDI", "CDD"):
                        continue

                    text_to_check = (
                        f"{title} {description}"
                    ).lower()

                    relevant_keywords = [
                        "développeur",
                        "developer",
                        "full stack",
                        "fullstack",
                        "intelligence artificielle",
                        "artificial intelligence",
                        "machine learning",
                        "deep learning",
                        "développeur ia",
                        "software engineer",
                        "python",
                        "llm",
                        "rag",
                    ]

                    if not any(
                        word in text_to_check
                        for word in relevant_keywords
                    ):
                        continue

                    seen_urls.add(full_url)

                    domain = detect_domain(
                        title,
                        description
                    )

                    content_hash = hashlib.sha256(
                        f"{title}|{company}|{location}".encode("utf-8")
                    ).hexdigest()

                    jobs.append({
                        "title": title,
                        "company": company,
                        "location": location,
                        "job_type": job_type,
                        "domain": domain,
                        "description": description,
                        "url": full_url,
                        "source": "indeed",
                        "published_at": None,
                        "first_seen_at": datetime.now(
                            timezone.utc
                        ).isoformat(),
                        "content_hash": content_hash
                    })

        finally:
            browser.close()

    print("\n========== RÉSULTAT INDEED ==========")
    print("Recherches effectuées:", len(SEARCH_KEYWORDS))
    print("Offres extraites:", len(jobs))

    return jobs
