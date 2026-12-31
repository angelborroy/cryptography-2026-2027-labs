# Python for number theory

A short reference for the practical "2. Practical: Number Theory on Hack The
Box". Run the examples in `python3` from the `tools` folder
(`cd ~/Downloads/crypto-lab/week-02/tools`). For a block with an indented
part (after `for` or `if`), save it in a file (`vi try_read.py`) and run
`python3 try_read.py`: at the `>>>` prompt you must press Enter on an empty
line after each indented part. The file example
needs a file of your own. The SymPy example needs `pip install sympy` first. The first practical's
`PYTHON.md` (folder `week-01/python-basics`) covers variables, `if`, loops, and
functions.

## Integers have no size limit

Python integers can have thousands of digits. You never lose digits, so you can
compute with 1024-bit or 2048-bit numbers directly.

```python
p = 2**127 - 1
print(p)
print(p.bit_length())
```

Output: the 39-digit number `170141183460469231731687303715884105727`, then `127`.
`bit_length()` gives the number of bits.

## Remainder, quotient, and powers

| Python | Math | Example | Result |
| --- | --- | --- | --- |
| `a % n` | $a \bmod n$ | `-7 % 5` | `3` |
| `a // n` | quotient, rounded down | `17 // 5` | `3` |
| `pow(a, b, n)` | $a^b \bmod n$, fast | `pow(3, 13, 7)` | `3` |
| `pow(a, -1, n)` | $a^{-1} \bmod n$ | `pow(17, -1, 60)` | `53` |
| `math.gcd(a, b)` | $\gcd(a, b)$ | `math.gcd(252, 198)` | `18` |

Do not write `a ** b % n` for large numbers. Python computes the whole power
first, and with a 1024-bit exponent that power is too large to compute. Use
`pow(a, b, n)`.

`pow(a, -1, n)` needs Python 3.8 or later. It raises
`ValueError: base is not invertible for the given modulus` when
$\gcd(a, n) \ne 1$. `math.gcd` needs `import math` first.

## Bytes, hexadecimal, and integers

Challenges often store data as hexadecimal text: two characters per byte.

```python
data = bytes.fromhex("48544221")
print(data)
print(list(data))
print(data.hex())
```

Output: `b'HTB!'`, then `[72, 84, 66, 33]`, then `48544221`. Looping over a
`bytes` value gives integers from 0 to 255. Build bytes back from a list with
`bytes([72, 84, 66, 33])`.

A whole message can also be one large integer:

```python
m = int.from_bytes(b"HTB!", "big")
print(m)
print(m.to_bytes((m.bit_length() + 7) // 8, "big"))
```

Output: `1213481505`, then `b'HTB!'`. `"big"` means that the first byte counts
most, like the first digit of a decimal number. `int_to_bytes(m)` in `ntools.py` does the same as the second line.

## Read numbers from a file

Many challenges give a text file such as:

```text
p = 23
g = 5
```

Read it into a dictionary (a table of names and values). To try it, first
create `data.txt` with these two lines (`vi data.txt`), or use the file of a
challenge:

```python
values = {}
for line in open("data.txt"):
    if "=" in line:
        name, value = line.split("=", 1)
        values[name.strip()] = value.strip()
print(values)
p = int(values["p"])
```

`split("=", 1)` cuts the line at the first `=`. `strip()` removes spaces and the
end-of-line character. `int(...)` turns the text into a number. If a value is a pair such
as `(12, 34)`, remove the brackets and split it at the comma:

```python
value = "(12, 34)"
parts = value.strip("() ").split(",")
a = int(parts[0])
b = int(parts[1])
print(a, b)
```

Output: `12 34`. `strip("() ")` removes brackets and spaces at both ends.
`parts[0]` is the first item of the list `parts`, and `parts[1]` the second.
`parts[-1]` is the last item, and `parts[-2]` the one before it.

## SymPy: primes and factorizations

SymPy is a Python library for mathematics. Install it once in the container
with `pip install sympy`.

```python
from sympy import factorint, isprime
print(isprime(561))
print(factorint(561))
print(factorint(1000002))
```

Output: `False`, then `{3: 1, 11: 1, 17: 1}`, then `{2: 1, 3: 1, 166667: 1}`.
`factorint` returns a dictionary: each prime factor with its exponent.
`list(factorint(n))` gives only the distinct primes. Factoring a large number
can take a long time. Press Ctrl+C to stop.

## Use the tools of `ntools.py`

Write your programs in the `tools` folder, next to `ntools.py`. Then:

```python
from ntools import inverse, is_generator, int_to_bytes
print(inverse(5, 256))
print(is_generator(2, 11, [2, 5]))
```

Output: `205`, then `True`. If you see
`ModuleNotFoundError: No module named 'ntools'`, run Python from the `tools`
folder.

## Talk to a server with `remote.py`

`remote.py` connects your program to a challenge server, so the program can
answer a question in time. This example needs a running HTB instance: replace
the address and the port with yours.

```python
from remote import Remote
server = Remote("94.237.53.82", 41234)
text = server.read_until("> ")
server.send_line(42)
server.read_all()
```

`server.read_until("> ")` waits for the text `> ` and returns everything that
the server sent up to it. `server.send_line(42)` sends `42` and a new line.
`server.read_all()` reads the rest and closes the connection. All three also
print what they read or send, so you see the conversation. The comment at the
top of `remote.py` (its docstring) shows the same example.
