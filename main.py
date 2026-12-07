"""Christmas Day Bitcoin Call — entry program.

Writes one short, reasoned Bitcoin outlook to /output/entry.txt.

The analysis is baked into this file as a constant: the grader runs the
program in a sandbox with no network, so nothing is fetched at run time.
Every figure in the text was checked against public sources on 7 Dec 2026
(CoinGecko for prices, Farside/TFTC for US spot ETF flows, futures pricing
for the 9 Dec FOMC decision) before the program was written.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 800
characters, not only white space, so the program refuses to write a text
outside that range instead of submitting something invalid.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,144 on 7 Dec, up 6.8% in 24 hours after a "
    "washout: $59,552 on 1 Dec to $43,042 on 6 Dec, down 28% in five "
    "days. US spot ETFs are still bleeding \u2014 $1.4B out so far in "
    "December, $7.1B over 30 days \u2014 though the 10-day outflow streak "
    "broke on 2 Dec with a $190M inflow, and cumulative inflows since "
    "launch still stand at $49.5B. The Fed is priced for a 25bp "
    "hike on 9 Dec, a headwind. Capitulation plus a bounce off $43k "
    "argues for partial recovery, not a V back to $60k. Call: $52,000 "
    "on Christmas Day, range $44,000\u2013$58,000, confidence 55%. Wrong "
    "if BTC closes below $43,042 or ETF outflows top $1B in a day again."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the analysis text, after checking it fits the gate."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 800:
        raise ValueError(
            "entry must be 1-800 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the analysis to the entry file and return its path."""
    text = build_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    path = write_entry()
    print("wrote %s (%d characters)" % (path, len(build_entry())))


if __name__ == "__main__":
    main()
