"""Automated checks for the Python prerequisite.

Part A checks pass from the start. Part B checks pass when the matching task
in exercises.py is complete.
"""

import unittest

import exercises


class PartAWorkedExamples(unittest.TestCase):
    def test_text_and_bytes_round_trip(self):
        data = exercises.text_to_bytes("crypto")
        self.assertEqual(data, b"crypto")
        self.assertEqual(exercises.bytes_to_text(data), "crypto")

    def test_hexadecimal_round_trip(self):
        encoded = exercises.bytes_to_hex(b"USJ")
        self.assertEqual(encoded, "55534a")
        self.assertEqual(exercises.hex_to_bytes(encoded), b"USJ")

    def test_base64_round_trip(self):
        encoded = exercises.bytes_to_base64(b"analyst")
        self.assertEqual(encoded, "YW5hbHlzdA==")
        self.assertEqual(exercises.base64_to_bytes(encoded), b"analyst")

    def test_invalid_hexadecimal_is_classified(self):
        category, detail = exercises.safe_hex_decode("not-hex")
        self.assertEqual(category, "ValueError")
        self.assertTrue(detail)

    def test_count_down(self):
        self.assertEqual(exercises.count_down(3), [3, 2, 1])

    def test_synthetic_fixture(self):
        record = exercises.parse_record(exercises.read_fixture())
        self.assertEqual(record["incident_id"], "SYNTHETIC-2027-001")
        self.assertEqual(record["encoded_owner"], "YW5hbHlzdA==")
        self.assertEqual(record["hex_tag"], "43525950544f")


class PartBTasks(unittest.TestCase):
    def test_task_1_is_printable_byte(self):
        for value in (9, 10, 13, 32, 65, 126):
            self.assertIs(exercises.is_printable_byte(value), True, value)
        for value in (0, 8, 11, 31, 127, 200, 255):
            self.assertIs(exercises.is_printable_byte(value), False, value)

    def test_task_2_printable_ratio(self):
        self.assertEqual(exercises.printable_ratio(bytes([97, 98, 0, 1])), 0.5)
        self.assertEqual(exercises.printable_ratio(b"text\n"), 1.0)
        self.assertEqual(exercises.printable_ratio(bytes(range(256))), 98 / 256)
        self.assertEqual(exercises.printable_ratio(b""), 0.0)

    def test_task_3_decode_fields(self):
        record = exercises.parse_record(exercises.read_fixture())
        self.assertEqual(exercises.decode_fields(record), {"owner": "analyst", "tag": "CRYPTO"})

    def test_task_4_power_mod_loop(self):
        self.assertEqual(exercises.power_mod_loop(7, 13, 19), 7)
        self.assertEqual(exercises.power_mod_loop(5, 0, 23), 1)
        for base, exponent, modulus in [(2, 10, 1000), (3, 200, 101), (12, 345, 6789)]:
            self.assertEqual(
                exercises.power_mod_loop(base, exponent, modulus),
                pow(base, exponent, modulus),
            )

    def test_task_5_letter_counts(self):
        self.assertEqual(exercises.letter_counts("A b a!"), {"a": 2, "b": 1})
        self.assertEqual(exercises.letter_counts("123 ..."), {})
        counts = exercises.letter_counts("Attack at dawn")
        self.assertEqual(counts["a"], 4)
        self.assertEqual(counts["t"], 3)


if __name__ == "__main__":
    unittest.main()
