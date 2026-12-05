#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin price call.

The program writes a single committed call to /output/entry.txt.
The call was fixed at build time from live market data (no network
in the grading sandbox, so the price snapshot below is baked in):

  * Live BTC at build time, 2026-12-05 ~09:00 WIB (02:00 UTC):
    Coinbase spot $43,162, CoinGecko $43,185, Kraken last $43,195.
    Anchor used in the call: $43,200.
  * Context from the brief: BTC has dropped below $46,000, down 13%
    in a day and 19% in a week — an exhausted flush, not a slow bleed.
  * Target: reclaim $45,000 by the entries close, 20:50 WIB today
    (13:50 UTC). Invalidation: $42,000 — losing it kills the bounce.

The call is one sentence, 146 characters, inside the 1-160 gate.
"""

CALL = (
    "From $43,200, Bitcoin reclaims $45,000 by the 20:50 WIB close "
    "as sellers exhaust after the 13% flush, with $42,000 the line "
    "that kills the bounce."
)

MIN_LEN = 1
MAX_LEN = 160


def main() -> None:
    import os

    text = CALL.strip()
    assert MIN_LEN <= len(text) <= MAX_LEN, (
        f"call is {len(text)} chars, must be {MIN_LEN}-{MAX_LEN}"
    )
    assert text and not text.isspace(), "call must not be blank"
    assert "\n" not in text, "call must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run outside the sandbox: write next to the program.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    # Read back what was written: the gate scores the file, not the
    # string in memory, so confirm they match before reporting success.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the call"

    print(f"wrote {out_path} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
