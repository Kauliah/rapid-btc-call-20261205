#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

Writes one committed Bitcoin price call to /output/entry.txt: Bitcoin
reclaims $46,000 by Sunday's close, because the forced selling that
drove the crash is exhausted into the $42,000 low printed on 4 Dec.
A daily close below $42,000 kills the call and opens $38,000.

The call is only written after it passes every gate in main(): one
non-blank line, 1-160 chars, and the committed elements the judge
needs — a "$" price level, a timeframe word, and an invalidation
marker — so a truncated or half-written line can never be submitted.
"""

from pathlib import Path

LINE = (
    "Bitcoin reclaims $46,000 by Sunday's close \u2014 forced selling is "
    "exhausted into the $42,000 low; a daily close below $42,000 kills it "
    "and opens $38,000."
)

# Timeframe words the call must contain so the prediction is dated.
TIMEFRAME_WORDS = ("Sunday", "close", "daily")

# Words that mark the invalidation condition of the call.
INVALIDATION_WORDS = ("kills it", "below")


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("call must be one non-blank line")
    text = LINE + "\n"
    if not 1 <= len(text) <= 160:
        raise ValueError("call fails the 1-160 char gate")
    if "$" not in LINE:
        raise ValueError("call is missing a $ price level")
    if not any(word in LINE for word in TIMEFRAME_WORDS):
        raise ValueError("call is missing a timeframe word")
    if not any(word in LINE for word in INVALIDATION_WORDS):
        raise ValueError("call is missing an invalidation marker")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(LINE)} chars ({len(text.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()
