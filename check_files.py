"""Verify the bundled files against SHA256SUMS. Extra user files are ignored.
Copyright (c) 2026 Markus Christian Schwankhardt. MIT license.
"""
from pathlib import Path
import hashlib
import re

base = Path(__file__).resolve().parent
seen = set()
lines = (base / "SHA256SUMS").read_text("ascii").splitlines()
if not lines:
    raise SystemExit("Empty manifest")
for line in lines:
    expected, name = line.split("  ", 1)
    if not re.fullmatch("[0-9a-f]{64}", expected) or name in seen:
        raise SystemExit("Invalid manifest entry")
    file = (base / name).resolve()
    if not file.is_relative_to(base) or not file.is_file():
        raise SystemExit("Missing or invalid file: " + name)
    actual = hashlib.sha256(file.read_bytes()).hexdigest()
    if expected != actual:
        raise SystemExit("Checksum mismatch: " + name)
    seen.add(name)
print("PASS", len(seen), "file checksums. Integrity check only.")
