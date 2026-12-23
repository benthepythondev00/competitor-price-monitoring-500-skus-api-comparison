#!/usr/bin/env python3
"""Verify live HTTP status of every cited source in the dataset."""

from __future__ import annotations

import argparse
import json
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "data" / "competitor_price_monitoring_500_skus_2026.json"
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
)
BOT_CHALLENGE_CODES = {202, 403, 429}


def fetch_status(url: str, timeout: float = 20.0) -> int | None:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "X-IE-Probe": "1"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return int(response.status)
    except urllib.error.HTTPError as exc:
        return int(exc.code)
    except Exception:
        return None


def verify(data: dict, timeout: float = 20.0) -> tuple[list[dict], bool]:
    rows = []
    all_ok = True
    for source in data["sources"]:
        status = fetch_status(source["url"], timeout=timeout)
        alternate = source.get("alternate_url")
        alternate_status = fetch_status(alternate, timeout=timeout) if alternate else None
        if status == 200:
            outcome = "live"
        elif status in BOT_CHALLENGE_CODES and alternate_status == 200:
            outcome = "bot challenge, alternate live"
        else:
            outcome = "failed"
            all_ok = False
        rows.append(
            {
                "url": source["url"],
                "label": source["label"],
                "role": source.get("role", ""),
                "status": status,
                "outcome": outcome,
                "alternate_url": alternate or "",
                "alternate_status": alternate_status,
            }
        )
    return rows, all_ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA_PATH)
    parser.add_argument("--timeout", type=float, default=20.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding="utf-8"))
    rows, all_ok = verify(data, timeout=args.timeout)
    if args.json:
        print(json.dumps({"ok": all_ok, "rows": rows}, indent=2))
    else:
        for row in rows:
            alt = ""
            if row["alternate_url"]:
                alt = f" | alternate HTTP {row['alternate_status']} {row['alternate_url']}"
            print(f"{row['outcome']:>26} | HTTP {row['status']} | {row['url']}{alt}")
        live = sum(1 for row in rows if row["outcome"] == "live")
        challenged = sum(1 for row in rows if row["outcome"] == "bot challenge, alternate live")
        print(
            f"Source check: {live} live, {challenged} bot-challenged with live alternate, "
            f"{len(rows) - live - challenged} failed."
        )
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
