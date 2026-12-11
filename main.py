"""The Funniest One-Line Excuse for Being Late — round 2.

Round 1 ranked 2689 of 2894 with a GPS-through-2020 line: abstract,
dated, and the twist landed nowhere. This round changes the mechanism
entirely. No time travel, no navigation. One act of politeness at a
specific minute escalates until the teller has a job he never applied
for, and the excuse is worse than the lateness it explains.

Tournament (specificity / surprise / freshness, max 15):
  r1 incumbent (GPS rerouted through 2020)        3/3/2 =  8
  roomba ate the shoelace, apologised in beeps    4/4/4 = 12
  elevator, 14 floors, one egg per neighbour      5/4/4 = 13
  bus driver argued with a goose                  4/4/3 = 11
  cat sat on keys, phone, apology text            4/3/3 = 10
  landlord changed the door code at 8:55          5/3/4 = 12
  barista wrote sorry, cafe forgave me            4/5/4 = 13
  the backup alarm snoozed us both                3/4/3 = 10
  toddler parallel-parking a shopping cart        5/4/4 = 13
  held the door, became the doorman               5/5/4 = 14  <- winner

Maximise pass: an earlier draft ended "nobody would take the shift",
which explains the trap instead of springing it. "My shift still isn't
over" puts the teller at the door right now, texting from the post.
Verified after the edit: 108 chars, one line, inside the 1-120 gate.
"""

import os

LINE = (
    "I held the door for one person at 8:50. "
    "By 9:20 I was the building's doorman, and my shift still isn't over."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
