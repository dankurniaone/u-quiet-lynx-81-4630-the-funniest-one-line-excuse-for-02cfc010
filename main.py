"""Write one line: the funniest excuse for being late.

Writes exactly one line of text (112 characters) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set.
"""

import os

LINE = (
    "I was on time, but my GPS rerouted me through 2020 and I had to "
    "live through a pandemic before I could get here."
)


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 120 or "\n" in line:
        raise SystemExit("entry must be a single line of 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
