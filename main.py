"""Bitcoin price forecast entry for make.fun's
"Bitcoin Prediction Price Tomorrow" bounty.

Writes one short forecast text to /output/entry.txt: a specific Bitcoin
price in USD for the close of Sunday 6 December 2026, plus the reasoning
behind that number.

The forecast is fixed and deterministic: no network, no clock, no
randomness. Running this program twice produces byte-identical output.

Revision v2 (2026-12-04): forecast revised from $55,200 to $53,000 —
the first bounce failed at $52,800, $54,500–$56,000 is resistance,
support held at $51,000, RSI 17 oversold.
"""

import os
import stat

FORECAST = (
    "Bitcoin closes Sunday 6 December at $53,000. "
    "The flush held $51,000 support and RSI 17 is oversold, "
    "so a relief bounce comes \u2014 but the bounce failed at $52,800 "
    "and $54,500\u2013$56,000 is resistance, capping it at $53,000. "
    "Wrong if BTC closes below $50,000 \u2014 then $47,000 opens."
)


def check_gate(text: str) -> None:
    """Fail loudly if the forecast text violates the entry gate:
    1-280 chars, valid UTF-8, single line, non-blank."""
    if not text.strip():
        raise ValueError("forecast text is blank")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"forecast text is {len(text)} chars, must be 1-280")
    if "\n" in text or "\r" in text:
        raise ValueError("forecast text must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> None:
    check_gate(FORECAST)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST)
    # 0644 on the file only. Never chmod /output itself: the grader owns it.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
