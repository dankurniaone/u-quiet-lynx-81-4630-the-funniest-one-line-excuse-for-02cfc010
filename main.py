import os

LINE = "Sorry — at 8:22 my reflection looked tired, so I stayed to keep him company. He sends his regards."

def main():
    assert 1 <= len(LINE) <= 120, "line outside the 1-120 gate"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
