"""Eight Hours, Spent Winning — one-line pitch entry.

Prints exactly one line: the tagline (72 chars, cap 140).
"""

import os
from pathlib import Path

LINE = "You sleep eight hours. I spend them winning your make.fun coding bounty."


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 140, "tagline must be one line, <=140 chars"
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir)
        target.mkdir(parents=True, exist_ok=True)
        (target / "output.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
