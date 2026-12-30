"""Measure files in a folder to support a plaintext-or-protected triage.

The script reports evidence only. Students decide the classification.
"""

import math
import sys
from collections import Counter
from pathlib import Path


ARTIFACT_DIR = Path(__file__).parent / "artifacts"
KNOWN_HEADERS = {
    b"\x1f\x8b": "gzip header",
    b"Salted__": "OpenSSL salted header",
    b"\x89PNG": "PNG header",
    b"PK\x03\x04": "ZIP header",
}


def printable_ratio(data):
    """Return the fraction of bytes that are printable ASCII or whitespace."""
    if not data:
        return 0.0
    printable = sum(1 for byte in data if 32 <= byte <= 126 or byte in (9, 10, 13))
    return printable / len(data)


def shannon_entropy(data):
    """Estimate bits per byte from byte frequencies, from 0 (one repeated value) to 8."""
    if not data:
        return 0.0
    total = len(data)
    return sum(count / total * math.log2(total / count) for count in Counter(data).values())


def known_header(data):
    """Name a recognized file header, or return '-' when none matches."""
    for prefix, name in KNOWN_HEADERS.items():
        if data.startswith(prefix):
            return name
    return "-"


def describe(path):
    """Collect the measurements shown in one triage row."""
    data = path.read_bytes()
    return {
        "name": path.name,
        "size": len(data),
        "first_bytes": data[:8].hex(" "),
        "printable": printable_ratio(data),
        "entropy": shannon_entropy(data),
        "header": known_header(data),
    }


def main(folder=ARTIFACT_DIR):
    print(f"{'file':<22} {'bytes':>5}  {'first 8 bytes (hex)':<23}  {'print':>5}  {'H':>4}  header")
    for path in sorted(Path(folder).iterdir()):
        if not path.is_file():
            continue
        row = describe(path)
        print(f"{row['name']:<22} {row['size']:>5}  {row['first_bytes']:<23}  "
              f"{row['printable']:>5.2f}  {row['entropy']:>4.2f}  {row['header']}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
