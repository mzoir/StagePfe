
from playwright.sync_api import sync_playwright
from urllib.parse import quote_plus, urljoin

QUERY = "stage PFE informatique"

URL = (
    "https://ma.indeed.com/jobs?q="
    + quote_plus(QUERY)
    + "&l=Maroc"
)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page(
        locale="fr-FR",
        viewport={"width": 1366, "height": 768}
    )

    try:
        print("Ouverture Indeed...")

        response = page.goto(
            URL,
            wait_until="domcontentloaded",
            timeout=60000
        )

        print("HTTP:", response.status if response else "N/A")
        print("TITLE:", page.title())

        page.wait_for_timeout(5000)

        cards = page.locator("div.job_seen_beacon")
        count = cards.count()

        print("Nombre de cartes:", count)

        for i in range(count):
            card = cards.nth(i)

            # Récupération du titre avec plusieurs sélecteurs
            title = ""

            title_link = card.locator("a.jcs-JobTitle")

            if title_link.count():
                title = (
                    title_link.get_attribute("aria-label") or ""
                ).strip()

                if not title:
                    title = (
                        title_link.locator("span").first
                        .get_attribute("title") or ""
                    ).strip()

                if not title:
                    title = title_link.inner_text().strip()

            if not title:
                h2 = card.locator("h2")
                if h2.count():
                    title = h2.first.inner_text().strip()

            # Entreprise
            company = ""
            company_el = card.locator(
                "[data-testid='company-name']"
            )

            if company_el.count():
                company = company_el.first.inner_text().strip()

            # Localisation
            location = ""
            location_el = card.locator(
                "[data-testid='text-location']"
            )

            if location_el.count():
                location = location_el.first.inner_text().strip()

            # Lien
            href = ""
            if title_link.count():
                href = title_link.first.get_attribute("href") or ""

            full_url = urljoin(
                "https://ma.indeed.com",
                href
            )

            print("\n---------------------")
            print("Titre:", title)
            print("Entreprise:", company)
            print("Localisation:", location)
            print("Lien:", full_url)

        page.screenshot(
            path="indeed_results.png",
            full_page=True
        )

    except Exception as error:
        print("Erreur:", error)

    finally:
        browser.close()
