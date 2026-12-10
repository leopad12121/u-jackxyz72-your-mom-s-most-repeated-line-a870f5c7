"""Write your mom's most repeated line, in one line, to /output/entry.txt.

The line is the all-caps text she sends when you don't pick up: three
missed calls, then the shout. Every kid who has seen that text knows she
means it.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "CALL ME BACK. I CALLED THREE TIMES. ARE YOU ALIVE OR WHAT? DO I HAVE TO COME THERE MYSELF?"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
