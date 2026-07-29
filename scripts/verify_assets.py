#!/usr/bin/env python3
"""Verify the bundled character assets before an image-generation task."""
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    ROOT / "assets/character-sheet.png": "ef14dbb56a628d38dae955db639f532393864e6861382b9d189c9a8ae3638a96",
    ROOT / "assets/expressions.png": "c009cbef3809eca3a214258030ae9e88118869c79ebb3237c145d6a2b5f2c144",
}

failed = False
for path, expected in EXPECTED.items():
    if not path.is_file():
        print(f"MISSING: {path}")
        failed = True
        continue
    actual = sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        print(f"CHANGED: {path}\n  expected {expected}\n  actual   {actual}")
        failed = True
    else:
        print(f"OK: {path}")

if failed:
    print("Character assets are missing or changed; stop before generating images.")
    sys.exit(1)

print("All character assets verified.")
