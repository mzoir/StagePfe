from dataclasses import dataclass
import json
import os

from pydantic import BaseModel, Field
from groq import Groq

@dataclass
class Job:
    title: str
    company: str = ""
    location: str = "Maroc"
    job_type: str = "Stage"
    domain: str = "Informatique"
    description: str = ""
    url: str = ""
    source: str = ""
    published_at: str = ""
    first_seen_at: str = ""
    content_hash: str = ""

class MatchingRequest(BaseModel):
    role: str = Field(min_length=2, max_length=200)
    skills: str = Field(min_length=2, max_length=3000)
    location: str = Field(default="Toutes les villes", max_length=100)
    job_type: str = Field(default="Tous", max_length=50)