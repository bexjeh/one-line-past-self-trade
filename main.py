"""One Line to Your Past Self Before That Trade — make.fun entry.

Writes one original line, addressed to my past self moments before one
specific trade, to /output/entry.txt.
"""

import os

# Gate: /output/entry.txt must be 1-280 chars of UTF-8 text, not only whitespace.
LINE = "Past me, listen: that 50x long on SOL at $212 you're about to open at 3 a.m. \u2014 the wick down to $198 in nine minutes is real, and so is the rent due Monday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line"


if __name__ == "__main__":
    main()
