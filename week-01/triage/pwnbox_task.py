"""Standalone triage task that prints the same result locally and in Pwnbox."""

import base64
import hashlib
import math
from collections import Counter


def printable_ratio(data):
    return sum(1 for b in data if 32 <= b <= 126 or b in (9, 10, 13)) / len(data)


def shannon_entropy(data):
    total = len(data)
    return sum(c / total * math.log2(total / c) for c in Counter(data).values())


def samples():
    random_looking = hashlib.shake_256(b"week-01-pwnbox").digest(2048)
    return {
        "text": b"Grade export runs every Friday at 18:00.\n" * 50,
        "base64": base64.b64encode(random_looking),
        "random": random_looking,
    }


def main():
    print("Safe task: PASS")
    for name, data in samples().items():
        print(f"{name:<7} printable {printable_ratio(data):.2f}  entropy {shannon_entropy(data):.2f}")


if __name__ == "__main__":
    main()
