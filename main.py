"""Funniest one-line excuse for being late.

Line: GPS reroutes through 2020 and a pandemic.
Tournament winner (14/15): setup "I was on time" strengthens the excuse,
2020 lands instantly as the pandemic year, ending closes the lateness loop.
Gate from RULES.txt: 1-120 chars, one line. Line is 112 chars.
Main-session finish: scaffold was built by two blocked attempts; main.py
written here, verified 112 chars exact.
"""
import os

LINE = "I was on time, but my GPS rerouted me through 2020 and I had to live through a pandemic before I could get here."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
