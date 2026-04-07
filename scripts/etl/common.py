"""Shared ETL helpers: paths, caching, rate limits. Spec §4.6."""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
CACHE = DATA / "cache"
INTERMEDIATE = DATA / "intermediate"
OUTPUT = DATA / "output"

for p in (CACHE, INTERMEDIATE, OUTPUT):
    p.mkdir(parents=True, exist_ok=True)


def cache_key(*parts: str) -> Path:
    h = hashlib.sha256("|".join(parts).encode()).hexdigest()[:16]
    return CACHE / f"{h}.json"


class RateLimiter:
    def __init__(self, per_sec: float) -> None:
        self.interval = 1.0 / per_sec
        self._last = 0.0

    def wait(self) -> None:
        now = time.monotonic()
        delta = now - self._last
        if delta < self.interval:
            time.sleep(self.interval - delta)
        self._last = time.monotonic()


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, sort_keys=True, indent=2))
