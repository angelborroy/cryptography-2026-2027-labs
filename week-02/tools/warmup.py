"""Warm-up: check the theory examples with Python. Run: python3 warmup.py"""

import math

from ntools import brute_dlog, egcd, int_to_bytes, inverse, is_generator

print("1. Remainders:", 17 % 5, -7 % 5, (9 + 5) % 12, (250 + 10) % 256)
print("2. Square and multiply:", pow(3, 13, 7))
print("3. gcd:", math.gcd(252, 198), math.gcd(17, 60))
print("4. Extended Euclid:", egcd(17, 60))
print("5. Inverse:", inverse(17, 60), pow(17, -1, 60))
try:
    inverse(4, 12)
except ValueError as error:
    print("6. No inverse:", error)
print("7. Fermat test of 561:", pow(2, 560, 561))
print("8. Powers of 3 mod 7:", [pow(3, k, 7) for k in range(1, 7)])
print("9. Is 2 a generator mod 11?", is_generator(2, 11, [2, 5]))
print("10. Is 3 a generator mod 13?", is_generator(3, 13, [2, 3]))
print("11. Discrete log of 5, base 3, mod 7:", brute_dlog(3, 5, 7))
print("12. Integer to text:", int_to_bytes(0x63727970746f))
