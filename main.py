import os
from pathlib import Path

LINE = "I didn't knock it over - I tapped it once for quality control, gravity did the rest, and the table has been living a lie about being level."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
