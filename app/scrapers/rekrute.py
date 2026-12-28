
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

URL = "https://www.stagiaires.ma/stage-emploi-maroc?q=stage+pfe"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "fr-FR,fr;q=0.9",
}

response = requests.get(URL, headers=headers, timeout=25)
print("HTTP:", response.status_code)
print("URL:", response.url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

print("TITLE:", soup.title.get_text(" ", strip=True) if soup.title else "N/A")
print("HTML SIZE:", len(response.text))

# كلمات تساعدنا على اكتشاف روابط عروض التدريب
keywords = ("stage", "pfe", "stagiaire", "emploi", "offre")

print("\n=== LIENS CANDIDATS ===")
found = 0

for link in soup.select("a[href]"):
    title = link.get_text(" ", strip=True)
    href = urljoin(URL, link["href"])

    if (
        title
        and any(word in (title + " " + href).lower() for word in keywords)
        and "stagiaires.ma" in href
    ):
        print(f"Titre : {title[:160]}")
        print(f"URL   : {href}")
        print("-" * 60)
        found += 1

print("Nombre de liens candidats:", found)

# Garder le HTML pour analyser les sélecteurs ensuite
with open("stagiaires_results.html", "w", encoding="utf-8") as f:
    f.write(soup.prettify())

print("HTML sauvegardé dans stagiaires_results.html")
