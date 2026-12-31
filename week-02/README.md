# Files for "2. Practical: Number Theory on Hack The Box"

The practical slides and the lab HTML page are on the course page in the PDU
([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)). The slides contain
the complete lesson. Copy commands from the lab HTML page, not from the PDF.

In this practical you solve Hack The Box (HTB) challenges in the course space
(the HTB area for this course).
Each challenge hides a flag: a secret text in the form `HTB{...}`.
This folder has only the tools for them:

- `tools/ntools.py`: small number-theory tools: the extended Euclidean
  algorithm, the modular inverse, a test for generators of a group, a search
  that tries every exponent, and a conversion from an integer to bytes;
- `tools/remote.py`: a helper that lets a Python program talk to a challenge
  server;
- `tools/warmup.py`: a program that checks the theory examples with those tools;
- `tools/PYTHON.md`: a short Python reference for this practical: `%`, `pow`,
  bytes and hexadecimal, reading numbers from a file, SymPy (a Python library
  for mathematics), and `remote.py`.

## 1. Get the files

On your computer, in PowerShell (Windows) or Terminal (macOS), with Docker
Desktop running, start the lab container of the first practical:

```bash
docker start -ai crypto-lab
```

Expected: the prompt `root@...:~/Downloads#`. If you see
`Cannot connect to the Docker daemon`, start Docker Desktop and wait until it
is running. If you see `No such container`, repeat part 1 of the first
practical; its steps are also in
[week-01/README.md](https://github.com/angelborroy/cryptography-2026-2027-labs/blob/main/week-01/README.md).

Then, in the container:

```bash
cd ~/Downloads/crypto-lab
git pull
cd week-02/tools
ls
```

Expected: `PYTHON.md  ntools.py  remote.py  warmup.py`. If `crypto-lab` does
not exist, follow the same week-01 README. If you used the GitHub ZIP in the
first practical, `git pull` says `not a git repository`: download the ZIP again
and replace the folder, as the first practical shows. If Git says your local
changes would be overwritten, follow "Get the files of a new practical" in the
`README.md` of the repository.

## 2. Install three tools

Run this once, in the container:

```bash
apt-get update
apt-get install -y unzip netcat-openbsd
pip install sympy
```

Expected: download lines, then `Successfully installed mpmath-... sympy-...`.
Lines with `debconf` or `warning`, the pip warning about the `root` user, and
`[notice]` lines about a new pip release are normal. Only a line that starts with `E:` or `ERROR:` is an error. If you
see `Temporary failure resolving`, check your network connection and run the
block again.

## 3. Run the warm-up

From `~/Downloads/crypto-lab/week-02/tools`:

```bash
python3 warmup.py
```

Expected: twelve numbered lines. The first is `1. Remainders: 2 3 2 4`, and the
last is `12. Integer to text: b'crypto'`. If you see `No such file`, run
`cd ~/Downloads/crypto-lab/week-02/tools` and try again.

## 4. The challenges

Sign in at [enterprise.hackthebox.com](https://enterprise.hackthebox.com) and
open the course space. Solve BabyEncryption, Gonna-Lift-Em-All, and Kewiri, as
the practical slides show. Keep the HTB files outside this repository:

```bash
mkdir -p ~/Downloads/htb
```

Expected: no output. Write your own programs in `tools`, next to `ntools.py`.
Do not share flags.

## 5. What you keep and what you submit

You do not submit the practical results. Keep them for the next class and for
the exam. What you submit for this topic is its exercise set, on the course
page in the PDU.

## 6. Start again from clean files

To restore the course files, run this in the container:

```bash
cd ~/Downloads/crypto-lab/week-02/tools
git restore ntools.py remote.py warmup.py PYTHON.md
```

Expected: no output. Your own programs stay, because Git does not track them.
If you used the GitHub ZIP, `git restore` says `not a git repository`: download
the ZIP again, replace the folder, and copy your own `.py` files back from
`~/Downloads/crypto-lab-old/week-02/tools`.
