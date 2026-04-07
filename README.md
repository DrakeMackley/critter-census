# Critter Census

> An interactive map of the world where you click anywhere on Earth and discover the critters that live there.

A bright, playful, kid-legible browser toy built on open biodiversity data (GBIF, IUCN, iNaturalist).

**Status:** Milestone 1 — Foundations (scaffold)

## Stack

- **Frontend:** SvelteKit (static adapter) + TypeScript
- **Map:** MapLibre GL JS + PMTiles
- **Data (browser):** DuckDB-WASM + Parquet
- **Viz:** D3
- **ETL:** Python (pandas, pyarrow, pandera, tippecanoe)
- **Hosting:** Cloudflare Pages + R2

## Develop

```bash
npm install
npm run dev
```

## Build

```bash
npm run build
```

## ETL

```bash
python -m venv .venv
source .venv/bin/activate  # .venv\Scripts\activate on Windows
pip install -r scripts/etl/requirements.txt
python scripts/etl/01_fetch_gbif.py
```

## License

MIT — see [LICENSE](./LICENSE).

See `../00 - Project Specification.md` for the full spec.
