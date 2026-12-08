#!/usr/bin/env python3
"""Write tomorrow's BTC price call to /output/entry.txt.

The call is fixed at build time: it was composed on 2026-12-08 from the
live BTC price (about $47,800, rebounding from the December 5 crash to
about $40,833) and the one catalyst that can move BTC inside the next
24 hours, the FOMC's December 9 decision (2:00pm ET). Markets price
roughly a 99% chance of a 25-basis-point hike, to 4.00-4.25%, and about
0% chance of a cut; the Fed last raised on September 16, to 3.75-4.00%.
"""

import os
import re

ENTRY = (
    "Tomorrow BTC breaks $49,000 toward $50,000 as the Fed's "
    "December 9 decision delivers the 25-basis-point hike markets have "
    "already priced at 99%, clearing the uncertainty that pinned BTC "
    "after its December 5 crash to $40,833. "
    "The call is dead if BTC closes below $46,000."
)


def main() -> None:
    text = ENTRY
    # Gate checks: 1-400 characters, no leading/trailing whitespace.
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of range"
    assert text == text.strip(), "entry has leading/trailing whitespace"
    # One or two sentences only.
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    assert 1 <= len(sentences) <= 2, f"sentence count {len(sentences)}"
    # The call must name tomorrow, BTC, a direction with a price path,
    # a catalyst, and an exact invalidation price.
    assert "Tomorrow" in text and "BTC" in text
    assert re.search(r"\$\d{2,3},\d{3}", text), "no invalidation price found"
    assert "dead if" in text, "no invalidation clause found"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # exactly the text, no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
