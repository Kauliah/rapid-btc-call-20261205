#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

Writes one committed Bitcoin price call to /output/entry.txt: Bitcoin
reclaims $46,000 by Sunday's close, because the forced selling that
drove the crash is exhausted into the $42,000 low printed on 4 Dec.
A daily close below $42,000 kills the call and opens $38,000.
"""

from pathlib import Path

LINE = (
    "Bitcoin reclaims $46,000 by Sunday's close \u2014 forced selling is "
    "exhausted into the $42,000 low; a daily close below $42,000 kills it "
    "and opens $38,000."
)


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("call must be one non-blank line")
    text = LINE + "\n"
    if not 1 <= len(text) <= 160:
        raise ValueError("call fails the 1-160 char gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(LINE)} chars ({len(text.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()
