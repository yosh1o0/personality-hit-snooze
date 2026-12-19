import os
from pathlib import Path

ENTRY_TEXT = "My alarm worked perfectly; it was my personality that hit snooze for forty minutes and then scheduled a follow-up meeting about it."

assert 1 <= len(ENTRY_TEXT) <= 160
assert "\n" not in ENTRY_TEXT


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
