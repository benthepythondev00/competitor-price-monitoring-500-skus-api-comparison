#!/usr/bin/env python3
"""Zero-slop, disclosure and consistency checks for the comparison guide."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPO_DIR = BASE_DIR.parent
README_PATH = REPO_DIR / "README.md"
DATA_PATH = REPO_DIR / "data" / "competitor_price_monitoring_500_skus_2026.json"
LOG_PATH = REPO_DIR / "docs" / "verification-log.md"

BANNED_CHARS = {
    "\u2014": "em dash",
    "\u2013": "en dash",
    "\u2012": "figure dash",
}

BANNED_PATTERNS = [
    r"\bdelve\b",
    r"\bdelving\b",
    r"\bseamless(?:ly)?\b",
    r"\bleverage(?:s|d|ing)?\b",
    r"\bgame[- ]changer\b",
    r"\bunlock(?:s|ed|ing)?\b",
    r"\btapestry\b",
    r"\bmoreover\b",
    r"\bit(?:'s| is) worth noting\b",
    r"\brevolutioniz(?:e|es|ed|ing)\b",
    r"\bcutting[- ]edge\b",
    r"\btransformative\b",
    r"\belevate(?:s|d|ing)?\b",
    r"\blorem ipsum\b",
    r"\bTODO\b",
    r"\bTBD\b",
    r"\bFIXME\b",
    r"\[insert",
]

REQUIRED_HEADINGS = [
    "# Monitor Competitor Prices for 500 SKUs With REST API Access",
    "## Quick answer",
    "## 500 SKU cost benchmark at a glance",
    "## Cost at 4 checks per day",
    "## Detailed tool breakdowns",
    "## Which option fits your 500 SKUs",
    "## Limits and honest caveats",
    "## How we verified this guide",
    "## Frequently asked questions",
    "## Sources",
]

DISCLOSURE_PREFIX = "Disclosure: I built and run PriceSentry by Listingrail"


def lint_text(text: str, label: str) -> list[str]:
    problems: list[str] = []
    for ch, name in BANNED_CHARS.items():
        if ch in text:
            problems.append(f"{label}: contains {name} (U+{ord(ch):04X})")
    for pattern in BANNED_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            problems.append(f"{label}: matches banned phrase {pattern}")
    return problems


def lint_readme(readme: str, data: dict, log_text: str = "") -> list[str]:
    problems = lint_text(readme, "README.md")
    if log_text:
        problems.extend(lint_text(log_text, "docs/verification-log.md"))
    problems.extend(lint_text(json.dumps(data), "data"))
    if DISCLOSURE_PREFIX not in readme:
        problems.append("README.md: missing upfront PriceSentry by Listingrail disclosure")
    if not data.get("disclosure", "").startswith(DISCLOSURE_PREFIX):
        problems.append("data: disclosure does not start with the required disclosure phrase")
    if "December 23, 2026" not in readme:
        problems.append("README.md: missing verified date December 23, 2026")
    if "500 SKUs" not in readme:
        problems.append("README.md: missing 500 SKUs query phrase")
    if "REST API" not in readme:
        problems.append("README.md: missing REST API query phrase")
    for heading in REQUIRED_HEADINGS:
        if heading not in readme:
            problems.append(f"README.md: missing heading {heading!r}")
    for url in data.get("cited_third_party_sources", []):
        if url not in readme:
            problems.append(f"README.md: missing cited third-party source {url}")
    for url in (
        "https://pricesentry.listingrail.com/pricing",
        "https://pricesentry.listingrail.com/mcp",
    ):
        if url not in readme:
            problems.append(f"README.md: missing live product URL {url}")
    if readme.count("Disclosure: I built and run PriceSentry by Listingrail") < 1:
        problems.append("README.md: disclosure must appear at least once")
    first_disclosure = readme.find(DISCLOSURE_PREFIX)
    first_heading = readme.find("## ")
    if first_disclosure == -1 or (first_heading != -1 and first_disclosure > first_heading):
        problems.append("README.md: disclosure must appear before the first section heading")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=Path, default=README_PATH)
    parser.add_argument("--data", type=Path, default=DATA_PATH)
    parser.add_argument("--log", type=Path, default=LOG_PATH)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    readme = args.readme.read_text(encoding="utf-8")
    data = json.loads(args.data.read_text(encoding="utf-8"))
    log_text = args.log.read_text(encoding="utf-8") if args.log.exists() else ""
    problems = lint_readme(readme, data, log_text)
    result = {"ok": not problems, "problems": problems}
    if args.json:
        print(json.dumps(result, indent=2))
    elif problems:
        for problem in problems:
            print(f"FAIL: {problem}")
    else:
        print("content lint passed")
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
