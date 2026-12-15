import os
from pathlib import Path

STATUS = (
    "Day 3 of my five-minute patch: I have a migration plan, a rollback "
    "diary, and custody arrangements for a semicolon I named Gerald."
)
assert 1 <= len(STATUS) <= 280


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STATUS + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
