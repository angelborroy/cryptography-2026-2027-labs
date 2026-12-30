# Files for "1. Practical: Plaintext or Protected?"

The practical slides and the lab HTML page (for copying commands) are on the
course page in the PDU ([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)).
The slides contain the complete lesson. All files are invented for teaching.
You need no extra Python packages. The practical asks you to check your
Hack The Box (HTB) Academy access through the link on the PDU; its Pwnbox task
is optional.

This folder contains:

- `triage/triage.py`: the script that measures the files;
- `triage/encode.py`: a short hexadecimal and Base64 example that you edit with `vi`;
- `triage/pwnbox_task.py`: the block of the optional Pwnbox part, saved as a program;
- `triage/artifacts/`: seven invented files to inspect;
- `python-basics/`: a Python check to do after class. It has its own README
  with all the steps.

## 1. Start the lab container

The lab container is a small Linux system that Docker runs on your computer.
Install Docker Desktop first (see the practical's appendix). Then, on your
computer, from any folder (PowerShell on Windows, Terminal on macOS), once:

```bash
docker run -it --name crypto-lab -v "$HOME/Downloads:/root/Downloads" -w /root/Downloads python:3.12-slim bash
```

Expected: the prompt changes to `root@...:~/Downloads#`. If you see
`Cannot connect to the Docker daemon`, start Docker Desktop and wait until it
is running. If the name is already in use, run `docker start -ai crypto-lab`.

In the container, once:

```bash
apt-get update
apt-get install -y git vim file
```

Expected: download lines, and no error at the end. If you see
`Temporary failure resolving`, check your network connection and run the
block again.

Type `exit` to leave. Next time, run `docker start -ai crypto-lab`.

Without Docker, install Python 3.9 or later, Git 2.34 or later, `vim`, and
`file`, as the practical's appendix shows. Then run the next commands in your
own terminal.

## 2. Get the files

In the container:

```bash
cd ~/Downloads
git clone https://github.com/angelborroy/cryptography-2026-2027-labs.git crypto-lab
cd crypto-lab/week-01/triage
```

Expected: `Cloning into 'crypto-lab'...` and no error. If you already cloned
the repository, run `cd ~/Downloads/crypto-lab` and `git pull` instead.

Without Git, open
[github.com/angelborroy/cryptography-2026-2027-labs](https://github.com/angelborroy/cryptography-2026-2027-labs),
click **Code**, then **Download ZIP**. The browser saves the ZIP in `Downloads`.
Do not extract it with a double-click. In the container:

```bash
cd ~/Downloads
python3 -m zipfile -e cryptography-2026-2027-labs-main.zip .
mv cryptography-2026-2027-labs-main crypto-lab
cd crypto-lab/week-01/triage
```

Expected: no error. If Safari already extracted the ZIP, skip the `python3`
line. If `mv` reports that `crypto-lab` exists, you already have the files:
run the last `cd` line.

## 3. Run the two programs

```bash
python3 triage.py
python3 pwnbox_task.py
```

Expected: a seven-row measurement table, then four lines. The first of the four
lines is `Safe task: PASS`. If you see `No such file`, run
`cd ~/Downloads/crypto-lab/week-01/triage` and try again.

## 4. What you keep and what you submit

You do not submit the practical results; keep them for the next class and for
the exam. You submit only the Python check, through the PDU, as described in its
README. Most commands only read the files. Some Git and vi steps change or
create a file on purpose. For a clean start, run `git restore .` from the
`triage` folder: it puts back every changed file.
