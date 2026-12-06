"""Write the competition entry to the output directory."""

import os
from pathlib import Path


def entry_path() -> Path:
    return Path(__file__).resolve().parent / "entry.txt"


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    text = entry_path().read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("entry.txt is empty")
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
