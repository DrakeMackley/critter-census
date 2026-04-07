"""Step 1 — Fetch GBIF taxonomy + occurrence slice.

Spec §4.6: idempotent, resumable, rate-limited (5 req/sec), cached.
Input scope: extant Mammalia + Aves with >= 10 occurrence records.
Outputs: data/intermediate/01_gbif/{taxa.parquet, occurrences.parquet}

STUB — fill in GBIF API calls per https://www.gbif.org/developer/summary.
"""
from __future__ import annotations

from common import INTERMEDIATE, RateLimiter

OUT = INTERMEDIATE / "01_gbif"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    _ = RateLimiter(per_sec=5)
    print(f"[01_fetch_gbif] stub — would write to {OUT}")
    # TODO:
    # - iterate classes Mammalia, Aves via /species/search?higherTaxonKey=...
    # - filter extant; dedupe synonyms via acceptedKey
    # - fetch occurrences via /occurrence/search, cap 1000/species, seed=42
    # - filter coordinateUncertaintyInMeters <= 10000, eventDate >= 1970
    # - write taxa.parquet, occurrences.parquet


if __name__ == "__main__":
    main()
