#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun bounty entry.

Writes one short plan (1-900 chars, UTF-8) to /output/entry.txt:
how someone makes $1,000 in the first week with an AI agent.
"""

import os


def build_plan() -> str:
    """Assemble the playbook text from its day-by-day steps."""
    leads = 40
    closes = 4
    price = 250
    close_rate = closes * 100 // leads
    takings = closes * price
    steps = [
        "Sell agent-built landing pages to local businesses with no website.",
        "Day 1: your agent pulls 40 dentists, plumbers and salons off Google "
        "Maps with no site, then builds each a one-page site (services, "
        "prices, booking button) from a free template, tailoring each to "
        "that business's reviews.",
        "Days 2-3: it emails every owner a live preview and the pitch: "
        "'Your page is ready - $250 once, live today, you keep it.'",
        "Days 4-7: it follows up once, takes payment by card or bank "
        "transfer, and hands the page over.",
        f"Close {closes} of {leads} ({close_rate}%): {closes} x ${price} = "
        f"${takings:,}; a fifth close covers ~3% fees and no-shows.",
        "Most replies land days 3-4, so cash arrives before day 7.",
        "Cost to start: $0 - free agent tier, free hosting, free email.",
        "No audience, no ads: the agent finds, builds and follows up; you "
        "only answer replies and take payment.",
        "Start today: pick one trade in your town, list 20 businesses with "
        "no website.",
    ]
    return " ".join(steps)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    plan = build_plan()
    # Gate: the entry must be 1-900 UTF-8 characters, not only whitespace.
    if not 1 <= len(plan) <= 900 or not plan.strip():
        raise ValueError("plan must be 1-900 non-blank characters")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(plan)


if __name__ == "__main__":
    main()
