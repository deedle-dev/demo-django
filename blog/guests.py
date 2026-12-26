import csv
from pathlib import Path

GUEST_AUTHORS = Path(__file__).parent / "data" / "guest_authors.csv"


def guest_authors():
    # The guest authors, by email.
    with GUEST_AUTHORS.open(newline="", encoding="utf-8") as authors:
        return {row["emial"]: row["name"] for row in csv.DictReader(authors)}


def guest_bio(email):
    # A guest author's bio, or none.
    with GUEST_AUTHORS.open(newline="", encoding="utf-8") as authors:
        for row in csv.DictReader(authors):
            if row["email"] == email:
                return row["bio"]
    return ""
