
import re
import unicodedata


INTERNSHIP_KEYWORDS = [
    "stage",
    "pfe",
    "fin d'etudes",
    "fin d'etude",
    "stagiaire",
    "internship",
    "intern",
    "pre-embauche",
    "pré-embauche",
    "stage de fin d'etudes",
]

TECH_KEYWORDS = [
    "informatique",
    "developpeur",
    "developer",
    "full stack",
    "fullstack",
    "backend",
    "back-end",
    "frontend",
    "front-end",
    "python",
    "laravel",
    "javascript",
    "java",
    "php",
    "flutter",
    "react",
    "vue.js",
    "intelligence artificielle",
    "machine learning",
    "deep learning",
    "data science",
    "data scientist",
    "llm",
    "rag",
    "devops",
    "software engineer",
    "ingenieur logiciel",
    "cybersecurite",
    "reseaux",
    "cloud",
    "big data",
    "sql",
]

PFE_KEYWORDS = [
    "pfe",
    "projet de fin d'etudes",
    "projet de fin d'etude",
    "stage de fin d'etudes",
    "stage de fin d'etude",
]

PRE_EMPLOI_KEYWORDS = [
    "pre-embauche",
    "pré-embauche",
    "pre embauche",
]


def normalize_text(text: str) -> str:
    """Lowercase text and remove accents for robust keyword matching."""
    text = (text or "").lower().strip()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(
        char for char in text
        if not unicodedata.combining(char)
    )
    text = text.replace("’", "'").replace("–", "-").replace("—", "-")
    text = re.sub(r"\s+", " ", text)
    return text


def classify_job(title: str, description: str = ""):
    """
    Return job classification or None if the offer does not match.

    Example:
        {"job_type": "PFE", "domain": "Python"}
    """
    title_normalized = normalize_text(title)
    description_normalized = normalize_text(description)
    text = f"{title_normalized} {description_normalized}"

    # Reject announcements that are clearly unrelated to IT.
    if not any(
        normalize_text(keyword) in text
        for keyword in TECH_KEYWORDS
    ):
        return None

    # Accept only internship/PFE/pre-hire announcements.
    if not any(
        normalize_text(keyword) in text
        for keyword in INTERNSHIP_KEYWORDS
    ):
        return None

    if any(
        normalize_text(keyword) in text
        for keyword in PRE_EMPLOI_KEYWORDS
    ):
        job_type = "Pré-embauche"
    elif any(
        normalize_text(keyword) in text
        for keyword in PFE_KEYWORDS
    ):
        job_type = "PFE"
    else:
        job_type = "Stage"

    domain = next(
        (
            keyword
            for keyword in TECH_KEYWORDS
            if normalize_text(keyword) in text
        ),
        "Informatique",
    )

    return {
        "job_type": job_type,
        "domain": domain,
    }


if __name__ == "__main__":
    examples = [
        ("Stage PFE Python et Machine Learning", "Développement de modèles IA"),
        ("Stage développeur Laravel", "API REST et PostgreSQL"),
        ("Comptable confirmé", "Gestion comptable"),
        ("Stage de fin d'études Data Science", "Analyse de données"),
    ]

    for title, description in examples:
        print(f"\nTitre : {title}")
        print("Classification :", classify_job(title, description))

import unicodedata


INTERNSHIP_KEYWORDS = [
    "stage", "pfe", "fin d'etudes", "fin d'etude",
    "stagiaire", "internship", "pre-embauche",
    "pre embauche",
]

TECH_KEYWORDS = [
    "informatique", "developpeur", "developer",
    "full stack", "fullstack", "backend", "frontend",
    "python", "laravel", "javascript", "java", "php",
    "flutter", "react", "vue.js", "intelligence artificielle",
    "machine learning", "deep learning", "data science",
    "data scientist", "llm", "rag", "devops",
    "software engineer", "ingenieur logiciel",
    "cybersecurite", "cloud", "big data", "sql",
]


def normalize_text(text):
    text = (text or "").lower()
    text = unicodedata.normalize("NFKD", text)
    return "".join(
        char for char in text
        if not unicodedata.combining(char)
    ).replace("’", "'")


def classify_job(title: str, description: str = ""):
    text = normalize_text(f"{title} {description}")

    if not any(keyword in text for keyword in TECH_KEYWORDS):
        return None

    if not any(keyword in text for keyword in INTERNSHIP_KEYWORDS):
        return None

    if "pre-embauche" in text or "pre embauche" in text:
        job_type = "Pré-embauche"
    elif any(word in text for word in ["pfe", "fin d'etudes", "fin d'etude"]):
        job_type = "PFE"
    else:
        job_type = "Stage"

    domain = next(
        (keyword for keyword in TECH_KEYWORDS if keyword in text),
        "informatique",
    )

    return {
        "job_type": job_type,
        "domain": domain,
    }
