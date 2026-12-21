"""Funniest Excuse for Sleeping Through Your Alarm — entry.

Task: one short line, at most 140 characters, the funniest excuse
for sleeping through your alarm, muttered half asleep with a
believable detail that makes the lie funnier. A judge compares
entries head to head on (in order) being on-subject, the bigger
laugh with fast setup/payoff, freshness over stock dead-phone or
broken-alarm lines, half-asleep believability, and economy.

Strategy: twelve candidates were drafted (dream-me snoozing,
stealing the neighbor's morning, cat-as-furniture law, blanket
science, pillow lawyer, buffering). The winner names the alarm
outright, gives the dream a concrete morning routine — showered,
made coffee — and lands the payoff last: the brain clocked the
sleeper in, so staying asleep felt like already being up. Blind
rounds hide the field's texts, so freshness is judged against the
stock tracks the brief itself warns about.

Final line: 107 characters (109 UTF-8 bytes, the em dash), well
inside the 140 gate, one line, no trailing newline.

The program is O(1): one constant, no network, no randomness, no
input. It validates the gate locally (UTF-8, 1-140 characters, one
line, not whitespace-only), writes the line byte-exactly to
/output/entry.txt, then re-reads it to prove no stray newline or
truncation crept in.
"""

from __future__ import annotations

import os

# Revised after a first run at 122 characters: contractions and the
# em dash make it sound blurted half asleep, "for the day" was dead
# weight, and the payoff now lands on the final words, "clocked me in".
ENTRY = (
    "Sorry—I heard the alarm in my dream, where I'd already "
    "showered and made coffee, so my brain clocked me in."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt does not match the entry")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
