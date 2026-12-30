"""Toy stream cipher, for teaching only: never use it for real data.

It mixes the message with a keystream made from the key and the nonce.
c1 and c3 reuse the same nonce, nonce-1.
"""
import hashlib


def toy_keystream(key, nonce, length):
    return hashlib.shake_256(key + nonce).digest(length)


def toy_encrypt(key, nonce, plaintext):
    stream = toy_keystream(key, nonce, len(plaintext))
    return bytes(p ^ s for p, s in zip(plaintext, stream))


key = b"synthetic-demo-key"
c1 = toy_encrypt(key, b"nonce-1", b"pay 10")
c2 = toy_encrypt(key, b"nonce-2", b"pay 10")
c3 = toy_encrypt(key, b"nonce-1", b"pay 99")
print(c1.hex(), c2.hex(), c3.hex())
print(bytes(a ^ b for a, b in zip(c1, c3)).hex())
