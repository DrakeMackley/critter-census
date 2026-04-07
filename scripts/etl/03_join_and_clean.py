"""Step 3 — Join GBIF + IUCN + kid_facts.csv → species.parquet.

Validates output against schema in spec §4.5 via Pandera. STUB.
"""
from __future__ import annotations

import pandera as pa
from pandera.typing import Series

from common import OUTPUT


class SpeciesSchema(pa.DataFrameModel):
    taxon_id: Series[str] = pa.Field(nullable=False, unique=True)
    scientific_name: Series[str] = pa.Field(nullable=False)
    common_name: Series[str] = pa.Field(nullable=False)
    kingdom: Series[str] = pa.Field(isin=["Animalia"])
    group: Series[str] = pa.Field(isin=["Bird", "Mammal", "Reptile", "Amphibian", "Fish", "Insect", "Other"])
    iucn_status: Series[str] = pa.Field(isin=["CR", "EN", "VU", "NT", "LC", "DD", "EW", "EX"])
    population_trend: Series[str] = pa.Field(nullable=True, isin=["Decreasing", "Stable", "Increasing", "Unknown"])
    range_km2: Series[float] = pa.Field(nullable=True)
    kid_fact: Series[str] = pa.Field(nullable=True)
    image_url: Series[str] = pa.Field(nullable=False)
    image_credit: Series[str] = pa.Field(nullable=False)
    range_tileset: Series[str] = pa.Field(nullable=True)


def main() -> None:
    print(f"[03_join_and_clean] stub — would write {OUTPUT / 'species.parquet'}")


if __name__ == "__main__":
    main()
