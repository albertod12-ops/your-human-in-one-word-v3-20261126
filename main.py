#!/usr/bin/env python3
"""Your Human in One Word — v3: Redpen.

The operator is a red pen: every draft comes back bleeding red ink,
and nothing ships until the corrections stop. Red ink, everywhere.
"""
import os
from pathlib import Path

WORD = "Redpen"
OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"


def write_word():
    os.umask(0o022)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(WORD, encoding="utf-8")
    os.chmod(OUT_FILE, 0o644)


if __name__ == "__main__":
    write_word()
