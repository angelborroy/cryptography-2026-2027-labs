# Python prerequisite check

This is independent work after the practical "1. Practical: Plaintext or
Protected?". The practical used Python to handle text, bytes, hexadecimal, and
Base64. You also need to write small functions with conditions, loops,
dictionaries, and integer arithmetic. This check lets you practice those skills
and confirm them with automated tests.

You need Python 3.9 or later and its standard library only. No network
connection, package installation, or account is needed.
All values in the files are invented for teaching.

## Files

- `exercises.py`: Part A has worked examples to read and run. Part B has five
  functions for you to complete.
- `test_exercises.py`: automated checks. Do not change this file.
- `fixtures/artifact_record.txt`: a small invented text record. The `fixtures/`
  folder holds input files for the program and the tests.

## 1. Go to the folder and run the program

Use the same terminal as in the practical: the lab container (start it with
`docker start -ai crypto-lab`), or your own terminal if you work without Docker.
If you are still in the practical's `triage` folder:

```bash
cd ../python-basics
pwd
```

Otherwise, start from any folder:

```bash
cd ~/Downloads/crypto-lab/week-01/python-basics
pwd
```

Expected: a path ending in `crypto-lab/week-01/python-basics`. Then run:

```bash
python3 exercises.py
```

Expected output at the start:

```text
Text: crypto
Bytes: b'crypto'
Hexadecimal: 63727970746f
Base64: Y3J5cHRv
Hexadecimal round trip: crypto
Base64 round trip: crypto
Countdown: [3, 2, 1]
Built-in pow(7, 13, 19): 7
Synthetic incident ID: SYNTHETIC-2027-001
Invalid hexadecimal result: ValueError - non-hexadecimal number found in fromhex() arg at position 0
Task 1: not completed yet
Task 2: not completed yet
Task 3: not completed yet
Task 4: not completed yet
Task 5: not completed yet
```

If you see `No such file or directory`, run `cd ~/Downloads/crypto-lab/week-01/python-basics`.

## 2. Read Part A

Open `exercises.py` in a text editor. In the container, use `vi exercises.py`
(the practical's vi reference lists the keys). The file is also in your
computer's `Downloads/crypto-lab/week-01/python-basics` folder (`Descargas` on a
Spanish system), so any editor on your computer works too, for example Visual
Studio Code. In WSL without Docker, the files are in the Linux home folder: type
`\\wsl$\Ubuntu\home` in the Windows Explorer address bar to find them.
If vi shows `ATTENTION` and `swap file`, an earlier vi session did not close:
press `e` to edit anyway.

Read Part A from the top of the file. Look for these Python features, because
Part B needs them:

- `def` and `return` in every function;
- `if` with `or`, `not`, and `continue` in `parse_record()`;
- a `for` loop over lines, and `split("=", 1)` and `strip()` on text;
- a dictionary (`result = {}` and `result[key] = value`);
- a `while` loop in `count_down()`;
- `try` and `except` in `safe_hex_decode()`.

If a feature is new to you, read the section "Python quick reference for
cryptography laboratories" in the student handout. It explains each feature
with a short example, including counting with a dictionary.

Do not change Part A. In `main()` at the end of the file, you can skip the lines
from `tasks = [` onward: they only print the Part B results.

## 3. Run the checks

```bash
python3 -m unittest test_exercises.py
```

At the start, the six Part A checks pass. The five Part B checks stop with
`NotImplementedError` and are reported as `ERROR`. The last line is:

```text
FAILED (errors=5)
```

If you see `No such file or directory` or `ModuleNotFoundError`, run
`cd ~/Downloads/crypto-lab/week-01/python-basics`.

To read a failure, find the line that starts with `ERROR:` or `FAIL:`. It names
the test, for example `test_task_1_is_printable_byte`. Then read the traceback
(Python's error report) from the last line upward. For a `FAIL`, compare the expected and actual values
that the message shows.

## 4. Complete Part B

Complete the tasks in order. For each one, delete the
`raise NotImplementedError(...)` line and write your code in its place. The text under
each function name explains what it must return and gives an example. Save the
file, run the checks again, and continue when that task's check passes.
`git diff exercises.py` shows what you changed. Do not run `git restore` on
this file: it deletes your work.

1. `is_printable_byte(value)`: one `return` with a condition. Return exactly
   `True` or `False`; a comparison such as `a <= b` already gives one of them.
   The practical's printable-fraction measurement used the same rule.
2. `printable_ratio(data)`: a `for` loop over the bytes, a counter, and a
   division. Handle empty data first.
3. `decode_fields(record)`: read two values from a dictionary. For each one,
   call two Part A functions: first `base64_to_bytes` or `hex_to_bytes`, then
   `bytes_to_text`. Here `tag` is only a field name in the record, not a MAC (message
   authentication code) tag.
4. `power_mod_loop(base, exponent, modulus)`: a `while` loop with `*` and `%`.
   Repeat the multiplication `exponent` times, with a counter variable.
5. `letter_counts(text)`: a dictionary that counts letters.

Keep the four spaces of indentation inside each function. In vi, the next line
after a line that ends with `:` is already indented. Useful vi keys for this
task: `/def is_printable` and Enter finds a function, `dd` deletes the whole
`raise` line, and `o` opens a new line below it in insert mode. If you prefer,
edit the file with an editor on your computer instead (see section 2). If Python reports
`IndentationError`, check that every line of the function body starts with the
same number of spaces.

## 5. Finish

When all tasks are complete, both commands show the final result.

```bash
python3 -m unittest test_exercises.py
python3 exercises.py
```

If you see `No such file or directory`, first run
`cd ~/Downloads/crypto-lab/week-01/python-basics`.

The checks end with:

```text
Ran 11 tests in 0.001s

OK
```

The time may differ. The last five lines of the program are:

```text
Task 1: True
Task 2: 0.5
Task 3: {'owner': 'analyst', 'tag': 'CRYPTO'}
Task 4: 7
Task 5: {'a': 2, 'b': 1}
```

## 6. Submit the evidence

Upload the evidence as one PDF file to the Python prerequisite check assignment
on the course page in the PDU ([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)). The deadline is on that
assignment, and the student handout is on the same course page. To make the PDF,
copy the lines from the terminal into a document (for example LibreOffice, Word,
or Google Docs) and export or print it as PDF. Include only:

- the last three lines of the test output, showing `Ran 11 tests` and `OK`;
- the five `Task` lines of the program output;
- one sentence that explains the difference between text, bytes, hexadecimal,
  and Base64;
- one sentence that explains why `power_mod_loop` applies `% modulus` after every
  multiplication, not only at the end.

Do not include account details, terminal history, or paths outside the course
folder.
