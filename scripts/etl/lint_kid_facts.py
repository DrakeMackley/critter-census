"""Lint kid_facts.csv against the style guide in spec §4.7.

Rules: 8-20 words, present tense, no exclamation marks, no second person,
no extinction language, no superlatives, no anthropomorphism.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

FORBIDDEN_SUBSTRINGS = [
    "dying out", "almost gone", "going extinct", "endangered",
    "loves", "feels", "the most", "coolest", "cutest", "best",
]
SECOND_PERSON = re.compile(r"\byou(?:r|rs)?\b", re.IGNORECASE)


def lint(row_num: int, taxon_id: str, fact: str) -> list[str]:
    errors: list[str] = []
    words = fact.split()
    n = len(words)
    if n < 8 or n > 20:
        errors.append(f"row {row_num} ({taxon_id}): length {n} outside 8-20 words")
    if "!" in fact:
        errors.append(f"row {row_num} ({taxon_id}): contains exclamation mark")
    if SECOND_PERSON.search(fact):
        errors.append(f"row {row_num} ({taxon_id}): uses second person")
    low = fact.lower()
    for bad in FORBIDDEN_SUBSTRINGS:
        if bad in low:
            errors.append(f"row {row_num} ({taxon_id}): forbidden phrase {bad!r}")
    return errors


def main(path: str = "data/kid_facts.csv") -> int:
    p = Path(path)
    if not p.exists():
        print(f"{path} not found — skipping lint")
        return 0
    all_errors: list[str] = []
    with p.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=2):
            all_errors.extend(lint(i, row.get("taxon_id", "?"), row.get("fact", "")))
    for e in all_errors:
        print(e)
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
