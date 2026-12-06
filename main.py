#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins - make.fun entry.

Writes one line of plain text to /output/entry.txt: a single-sentence
roast of overhyped AI agents.

The roast: "Your 'autonomous agent' is a cron job with a logo, a
waitlist, and a human on call to do the autonomous part."

The angle is the autonomy hype itself, not the stock chatbot bits
(hallucinating, apologising, stealing jobs). A cron job with a logo
and a waitlist is the whole startup costume; the punch is the turn
at the end, where the "autonomous" part turns out to be a human on
call. One concrete image, one sharp turn, no second sentence, no
named person or company.

Deterministic: the same bytes on every run, as the harness requires,
and the gate requires 1-160 UTF-8 characters. Stdlib only, no
network, no environment secrets, no input data.
"""

import os

LINE = (
    "Your 'autonomous agent' is a cron job with a logo, a waitlist, "
    "and a human on call to do the autonomous part."
)


def validate_entry():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only white space, and a single sentence.
    # Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-160")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    if LINE.strip().count(".") != 1 or not LINE.strip().endswith("."):
        raise ValueError("entry must be a single sentence")


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read back and verify: the file the judge reads must be exactly
    # the line, nothing more.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt round-trip mismatch"
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


def main():
    validate_entry()
    write_entry()


if __name__ == "__main__":
    main()
