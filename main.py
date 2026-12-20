"""Write a toddler's one-line bedtime negotiation to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I'm not tired, my eyes are just practicing blinking for a really "
    "long time, so one more story."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
