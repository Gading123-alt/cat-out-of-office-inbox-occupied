"""Write the cat's out-of-office auto-reply to the output directory."""

import os
from pathlib import Path

LINE = (
    "Out of office: my servant Dave is on vacation till Monday. "
    "The spare feeds me at 6, 12, and on scream; "
    "I sit on this inbox and stand for no one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
