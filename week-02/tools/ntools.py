"""Small number-theory tools for the practical.

Import them in your own programs in this folder:

    from ntools import egcd, inverse, is_generator, brute_dlog, int_to_bytes

Python already has most of what you need: `%`, `pow(a, b, n)`, `pow(a, -1, n)`,
and `math.gcd`. These functions show the same ideas step by step.
"""


def egcd(a, b):
    """Extended Euclid: return (g, s, t) with s*a + t*b == g == gcd(a, b)."""
    s0, s1, t0, t1 = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        s0, s1 = s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
    return a, s0, t0


def inverse(a, n):
    """Return the inverse of a modulo n, or raise ValueError if gcd(a, n) != 1."""
    g, s, _ = egcd(a % n, n)
    if g != 1:
        raise ValueError(f"{a} has no inverse modulo {n}: gcd is {g}")
    return s % n


def is_generator(g, p, prime_factors):
    """Generator test in Z_p*: g^((p-1)/q) != 1 for every prime q that divides p-1.

    prime_factors is the list of the distinct primes q that divide p - 1.
    """
    return all(pow(g, (p - 1) // q, p) != 1 for q in prime_factors)


def brute_dlog(g, h, p):
    """Try every exponent: return x with pow(g, x, p) == h, or None. Small p only."""
    value = 1
    for x in range(p - 1):
        if value == h:
            return x
        value = value * g % p
    return None


def int_to_bytes(m):
    """Turn a non-negative integer into bytes, most significant byte first."""
    return m.to_bytes((m.bit_length() + 7) // 8, "big")
