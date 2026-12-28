
import hashlib
import re
import unicodedata

from datetime import datetime, timezone
from html import unescape
from urllib.parse import (
    urlsplit,
    urlunsplit,
    parse_qsl,
    urlencode,
)


def clean_text(text: str) -> str:
    """
    Nettoie le texte récupéré depuis les pages web ou les flux RSS.
    Supprime les balises HTML, les entités HTML et les espaces inutiles.
    """
    if not text:
        return ""

    text = unescape(str(text))
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def normalize_url(url: str) -> str:
    """
    Normalise une URL pour éviter les doublons.
    Supprime les paramètres de suivi comme utm_source et fbclid.
    """
    if not url:
        return ""

    url = url.strip()
    parts = urlsplit(url)

    if parts.scheme.lower() not in ("http", "https"):
        return ""

    # Supprimer les paramètres de tracking publicitaire
    query_params = parse_qsl(
        parts.query,
        keep_blank_values=True,
    )

    filtered_params = [
        (key, value)
        for key, value in query_params
        if not key.lower().startswith("utm_")
        and key.lower() not in {
            "fbclid",
            "gclid",
            "dclid",
            "mc_cid",
            "mc_eid",
        }
    ]

    # Normaliser le chemin sans modifier la casse
    path = parts.path.rstrip("/") or "/"

    return urlunsplit((
        parts.scheme.lower(),
        parts.netloc.lower(),
        path,
        urlencode(filtered_params, doseq=True),
        "",  # Supprimer le fragment #...
    ))


def make_hash(title: str, company: str = "") -> str:
    """
    Génère une empreinte SHA-256 à partir du titre et de l'entreprise.
    Utile pour repérer les annonces similaires.
    """
    normalized_title = normalize_for_hash(title)
    normalized_company = normalize_for_hash(company)

    value = f"{normalized_title}|{normalized_company}"

    return hashlib.sha256(
        value.encode("utf-8")
    ).hexdigest()


def normalize_for_hash(text: str) -> str:
    """Normalise les accents, la casse et les espaces pour le hash."""
    text = clean_text(text).lower()
    text = unicodedata.normalize("NFKD", text)

    text = "".join(
        char
        for char in text
        if not unicodedata.combining(char)
    )

    return re.sub(r"\s+", " ", text).strip()


def current_timestamp() -> str:
    """Retourne la date et l'heure actuelles en UTC au format ISO 8601."""
    return datetime.now(timezone.utc).isoformat()


if __name__ == "__main__":
    print("=== TEST NORMALIZER ===")

    html_text = "<p> Stage PFE &amp; Développement Python </p>"
    print("Texte nettoyé :", clean_text(html_text))

    url = (
        "https://Example.com/jobs/123/"
        "?utm_source=google&fbclid=abc&lang=fr#details"
    )
    print("URL normalisée :", normalize_url(url))

    print(
        "Hashes identiques :",
        make_hash("Stage PFE Python", "ACME")
        == make_hash(" stage pfe PYTHON ", " acme "),
    )

    print("Date UTC :", current_timestamp())
