import os
from pathlib import Path

LINE = "I did not knock it over. I conducted a gravity inspection, it failed immediately, and frankly the table should be embarrassed for presenting it."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
