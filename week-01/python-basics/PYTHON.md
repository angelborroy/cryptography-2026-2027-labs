# Python quick reference for the cryptography practicals

This file explains the Python features that the practical and the Python
prerequisite check use, each with a short example. You can read it on GitHub,
or open it in any editor.

Python distinguishes text from bytes, and this difference matters in every laboratory. A `str` holds text: a sequence of characters that people read. A `bytes` object holds raw bytes: numbers from 0 to 255 that files, networks, and cryptographic functions process. You convert text to bytes with `encode("utf-8")` and bytes back to text with `decode("utf-8")`. Neither operation uses a key, so neither protects anything.

## Run a script

From the `triage` folder (`~/Downloads/crypto-lab/week-01/triage`):

```bash
python3 triage.py
```

Expected: a seven-row measurement table. If you see `No such file`, run `cd ~/Downloads/crypto-lab/week-01/triage`.

The practical also uses a second form: `python3 -` followed by a here document (heredoc). The shell, the program that reads your commands, sends all lines up to the final `PY` line to Python as a program. Each such block starts Python again from zero, so variables do not carry over from one block to the next.

When a program fails, Python prints a traceback. Read it from the last line upward. The last line gives the type of exception (error) and its message, for example `UnicodeDecodeError: 'utf-8' codec can't decode byte`. The lines above show the path of function calls that led there, with file names and line numbers.

## Values, functions, and imports

```python
import base64

def text_to_bytes(text):
    return text.encode("utf-8")

message = "crypto"
data = text_to_bytes(message)
```

`import` loads a module: a file of ready-made functions. `base64` is part of Python's standard library, the modules that come with Python. `def` defines a function: a named block of code that you can run many times. `return` sends its result back to the code that called the function. `message` is a variable that names the text value "crypto", and `data` names the bytes value that the function returns.

## Hexadecimal and Base64 round trips

A round trip converts bytes to text and back again.

```python
hex_text = data.hex()
assert bytes.fromhex(hex_text) == data

b64_text = base64.b64encode(data).decode("ascii")
assert base64.b64decode(b64_text, validate=True) == data
```

`assert` stops the program with an error if the condition is false. Here it confirms that both round trips give back the original bytes. The `validate=True` option makes Base64 decoding reject characters that are not among the 64 Base64 characters, instead of silently ignoring them.

## Loops and files

```python
from pathlib import Path

for path in sorted(Path("artifacts").iterdir()):
    data = path.read_bytes()
    print(path.name, len(data), data[:8].hex(" "))
```

A `for` loop runs the indented lines once for each item, here once per file. `read_bytes()` returns the raw bytes of a file, which is what tools such as `file` and `od` inspect. `len(data)` gives the number of bytes; for a list, the number of values. `data[:8]` is a slice: the first eight bytes. A `for` loop over bytes gives one number from 0 to 255 at a time, so a counter can grow in a loop:

```python
zeros = 0
for b in data:
    if b == 0:
        zeros = zeros + 1
```

A list, such as `items = [3, 2, 1]`, holds values in order. `items[0]` is 3, its first value: Python counts positions from 0. Indentation is part of Python's syntax, so keep the spaces when you copy code.

## Handling errors

```python
try:
    text = data.decode("utf-8")
except UnicodeDecodeError:
    text = None
```

`try` runs code that may fail. `except` names the error you expect and says what to do instead. Use it only for errors you understand. Catching every error hides real bugs.

## Conditions

```python
value = 65
if 32 <= value <= 126:
    kind = "printable"
elif value in (9, 10, 13):
    kind = "tab or line break"
else:
    kind = "other"
```

`if` runs its indented block only when the condition is true. `elif` ("else if") tests another condition when the first one was false, and `else` runs in every other case. `value in (9, 10, 13)` is true when `value` is one of those three numbers. Conditions combine with `and`, `or`, and `not`. Python allows chained comparisons such as `32 <= value <= 126`, which means "value is at least 32 and at most 126". Inside a loop, `continue` skips to the next item, and `break` leaves the loop: for example, `if b == 0: break` stops at the first zero byte.

## While loops

```python
current = 3
while current > 0:
    print(current)
    current = current - 1
```

A `while` loop repeats its block as long as its condition is true. Use it when you do not know in advance how many steps are needed, or when you count steps yourself. Make sure that something in the block changes the condition; otherwise the loop never ends. If a program seems to hang, press Ctrl+C to stop it.

## Dictionaries and text methods

```python
record = {}
key, value = "incident_id = SYNTHETIC".split("=", 1)
record[key.strip()] = value.strip()

counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
```

A dictionary maps keys to values. `{"a": 1, "b": 2}` creates a dictionary with two entries. In Python, a dictionary key is the name of an entry, not a cryptographic key. `record["incident_id"]` reads a value, and `record["owner"] = "x"` adds or replaces one. If the key is missing, Python stops with the error `KeyError`; `counts.get(letter, 0)` gives 0 instead. After the loop, `counts` is `{'b': 1, 'a': 3, 'n': 2}`.

Text values have methods: functions that you call with a dot, such as `text.strip()`. `split("=", 1)` cuts at the first `=` only, `strip()` removes spaces at both ends, `lower()` gives lowercase, and `isalpha()` tests for a letter. `ord("A")` gives the number 65 for a character, and `chr(66)` gives back `"B"`.

## Integers and modular arithmetic

`**` is the power operator: `2 ** 3` is 8. Python integers have no fixed size: `2 ** 100` is computed exactly. `/` gives a decimal number: `1 / 2` is `0.5`. `//` is integer division and `%` is the remainder, so `17 // 5` is 3 and `17 % 5` is 2. The result of `% n` is always between $0$ and $n - 1$ when $n$ is positive, even when the left number is negative: `-3 % 26` is 23. This is modular arithmetic: arithmetic in which numbers wrap around at $n$, like the hours on a clock.

`pow(b, e, m)` computes $b^e \bmod m$ (the remainder of $b^e$ divided by $m$, like `b ** e % m`) quickly: `pow(7, 13, 19)` is 7. It takes the remainder after every multiplication. The numbers stay small, and the result is the same. Never compute `b ** e % m` for large numbers: it first builds a huge number.

## Write and test your own functions

The prerequisite check in `~/Downloads/crypto-lab/week-01/python-basics` puts these features together. Its `exercises.py` has worked examples and five functions to complete: test one byte, compute the printable fraction, decode two dictionary fields, compute $b^e \bmod m$ with a `while` loop, and count letters. Run the supplied tests after each change, from the `python-basics` folder (`cd ../python-basics` from `triage`):

```bash
python3 -m unittest test_exercises.py
```

Expected at the start: `Ran 11 tests` and `FAILED (errors=5)`. If you see `No such file`, run `cd ~/Downloads/crypto-lab/week-01/python-basics`.

`unittest` runs every test in `test_exercises.py`. Each test calls one of your functions and compares the result with the expected value. A line starting with `ERROR:` means your code stopped with an error (an exception); `FAIL:` means it returned a wrong value. The folder's README gives every step and the final expected output.

## Check your understanding

1. Are `"crypto".encode("utf-8")` and `b"crypto"` the same value? What type do they have?
2. `counts` has no entry for `"z"`. What does `counts.get("z", 0)` give, and what does `counts["z"]` do?
3. A test reports `ERROR:` and another one `FAIL:`. What does each word mean?

## Answers

1. Yes. Both are the same `bytes` value, the bytes 99, 114, 121, 112, 116, 111.
2. `counts.get("z", 0)` gives 0. `counts["z"]` stops the program with the error `KeyError`.
3. `ERROR:` means your code stopped with an error (an exception). `FAIL:` means it returned a wrong value.
