"""Restart Required to Update: The Honest One-Line Popup."""

from os import environ
from pathlib import Path


ENTRY = (
    'Restart required to install updates. Your administrator disabled "Later" '
    'before leaving for the weekend. [Restart now] [Contact administrator]'
)


if __name__ == "__main__":
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
