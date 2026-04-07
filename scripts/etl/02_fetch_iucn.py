"""Step 2 — Fetch IUCN Red List status + range polygons.

Rate limit: 1 req/sec. Unmatched species get iucn_status='DD'.
STUB.
"""
from __future__ import annotations

from common import INTERMEDIATE, RateLimiter

OUT = INTERMEDIATE / "02_iucn"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    _ = RateLimiter(per_sec=1)
    print(f"[02_fetch_iucn] stub — would write to {OUT}")


if __name__ == "__main__":
    main()
