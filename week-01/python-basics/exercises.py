"""Python prerequisite check for the cryptography laboratories.

Part A contains worked examples: read them, run them, and do not change them.
Part B contains five functions for you to complete. In each one, replace the
`raise NotImplementedError` line with your own code. `raise` stops a function
with an error; here it marks the work that is still missing. The checks in
test_exercises.py tell you when each function is correct.
"""

import base64
from pathlib import Path


FIXTURE_PATH = Path(__file__).parent / "fixtures" / "artifact_record.txt"


# Part A: worked examples


def text_to_bytes(text):
    """Encode text explicitly as UTF-8 bytes."""
    return text.encode("utf-8")


def bytes_to_text(data):
    """Decode UTF-8 bytes explicitly as text."""
    return data.decode("utf-8")


def bytes_to_hex(data):
    """Represent bytes as hexadecimal text."""
    return data.hex()


def hex_to_bytes(hex_text):
    """Recover bytes from valid hexadecimal text."""
    return bytes.fromhex(hex_text)


def bytes_to_base64(data):
    """Represent bytes as Base64 ASCII text."""
    return base64.b64encode(data).decode("ascii")


def base64_to_bytes(base64_text):
    """Recover bytes from Base64 ASCII text, rejecting invalid characters."""
    return base64.b64decode(base64_text, validate=True)


def read_fixture(path=FIXTURE_PATH):
    """Read the small synthetic text file in fixtures/."""
    return path.read_text(encoding="utf-8")


def parse_record(record_text):
    """Turn key=value lines into a dictionary.

    Blank lines, comment lines that start with #, and lines without = are
    skipped. split("=", 1) splits only at the first = sign.
    """
    result = {}
    for line in record_text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        result[key.strip()] = value.strip()
    return result


def safe_hex_decode(hex_text):
    """Return a result category instead of stopping with a traceback."""
    try:
        return "ok", bytes.fromhex(hex_text)
    except ValueError as error:
        return "ValueError", str(error)


def count_down(start):
    """Use a while loop and return every visited integer."""
    values = []
    current = start
    while current > 0:
        values.append(current)
        current = current - 1
    return values


# Part B: complete these functions


def is_printable_byte(value):
    """Return True if a byte value is printable text, otherwise False.

    Printable means 32 to 126 (visible characters and space), or one of
    9 (tab), 10 (line feed), and 13 (carriage return).
    Example: is_printable_byte(65) is True; is_printable_byte(0) is False.
    """
    raise NotImplementedError("Task 1: complete is_printable_byte")


def printable_ratio(data):
    """Return the share of bytes in data that are printable, from 0.0 to 1.0.

    Use a for loop and is_printable_byte. Return 0.0 for empty data.
    Example: printable_ratio(bytes([97, 98, 0, 1])) is 0.5, because two of
    the four bytes (97 is "a", 98 is "b") are printable.
    """
    raise NotImplementedError("Task 2: complete printable_ratio")


def decode_fields(record):
    """Return a new dictionary with two decoded text values from a record.

    record["encoded_owner"] is Base64 text; record["hex_tag"] is hexadecimal
    text. Return {"owner": ..., "tag": ...} with both values decoded to str.
    Use the Part A functions.
    """
    raise NotImplementedError("Task 3: complete decode_fields")


def power_mod_loop(base, exponent, modulus):
    """Return base raised to exponent, modulo modulus, using a while loop.

    Start with result = 1. Multiply by base once per step, and take the
    remainder with % modulus after every multiplication, so numbers stay small.
    Do not call pow() here. Example: power_mod_loop(7, 13, 19) is 7.
    """
    raise NotImplementedError("Task 4: complete power_mod_loop")


def letter_counts(text):
    """Count how often each letter appears, ignoring case and non-letters.

    Return a dictionary such as {"a": 2, "b": 1} for "A b a!".
    Use str.isalpha() to test a character and str.lower() to ignore case.
    """
    raise NotImplementedError("Task 5: complete letter_counts")


def main():
    sample_text = "crypto"
    sample_bytes = text_to_bytes(sample_text)
    sample_hex = bytes_to_hex(sample_bytes)
    sample_base64 = bytes_to_base64(sample_bytes)

    print("Text:", sample_text)
    print("Bytes:", sample_bytes)
    print("Hexadecimal:", sample_hex)
    print("Base64:", sample_base64)
    print("Hexadecimal round trip:", bytes_to_text(hex_to_bytes(sample_hex)))
    print("Base64 round trip:", bytes_to_text(base64_to_bytes(sample_base64)))
    print("Countdown:", count_down(3))
    print("Built-in pow(7, 13, 19):", pow(7, 13, 19))

    record = parse_record(read_fixture())
    print("Synthetic incident ID:", record["incident_id"])

    error_name, error_detail = safe_hex_decode("not-hex")
    print("Invalid hexadecimal result:", error_name, "-", error_detail)

    tasks = [
        ("Task 1", lambda: is_printable_byte(65)),
        ("Task 2", lambda: printable_ratio(bytes([97, 98, 0, 1]))),
        ("Task 3", lambda: decode_fields(record)),
        ("Task 4", lambda: power_mod_loop(7, 13, 19)),
        ("Task 5", lambda: letter_counts("A b a!")),
    ]
    for name, task in tasks:
        try:
            print(name + ":", task())
        except NotImplementedError:
            print(name + ": not completed yet")


if __name__ == "__main__":
    main()
