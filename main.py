"""One Line From Your Suitcase After the Trip — make.fun entry.

Writes one line to /output/entry.txt. Gate: 1-160 UTF-8 characters.

Why (25 candidates, criterion-sliced head-to-head — see CANDIDATES.md):
  C1 suitcase voice, specific grievance: sat on to force the zip
     shut, then left unopened by the door for a week — two
     grievances only a suitcase can have, stacked in one report.
  C2 accused immediately: "You sat on me" makes the traveller the
     defendant in the second word.
  C3 deadpan, tired, no winking: flat report, flat sentence.
  C4 compact and clean: every word load-bearing.
  C5 twist, not generic: what is sealed inside becomes yours.
Second pass: "The dirty socks are yours now" became "Whatever's
fermenting in here is yours now" — socks narrow the recognition to
one item; fermenting covers every traveller's sealed laundry and
is the tired, specific verb the deadpan criterion rewards, at no
clarity cost. "Close the zip" kept over "shut the zip": close is
the plainer word a tired suitcase would use.
"""

import os

LINE = (
    "You sat on me to close the zip, then left me unopened by the "
    "door for a week. Whatever's fermenting in here is yours now."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip() and "\n" not in line
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
