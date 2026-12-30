# Practical files: Plaintext or Protected?

The practical slides, with the complete lesson, and the lab HTML page are on
the course page in the PDU ([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)).
All files are invented for teaching. You need no Hack The Box (HTB) account and
no extra Python packages.

This folder contains:

- `triage/triage.py`: the script that measures the files;
- `triage/encode.py`: a short hexadecimal and Base64 example that you edit with `vi`;
- `triage/pwnbox_task.py`: a short program that needs no other files;
- `triage/artifacts/`: seven invented files to inspect;
- `python-basics/`: a Python check to do after class. It has its own README
  with all the steps.

## 1. Start the lab container

Install Docker Desktop first (see the practical's appendix). Then, on your
computer (PowerShell on Windows, Terminal on macOS), once:

```bash
docker run -it --name crypto-lab -v "$HOME/Downloads:/root/Downloads" -w /root/Downloads python:3.12-slim bash
```

Expected: the prompt changes to `root@...:~/Downloads#`. In the container, once:

```bash
apt-get update
apt-get install -y git vim file
```

Type `exit` to leave. Next time, run `docker start -ai crypto-lab`. Without
Docker, install Python 3.9 or later, `git`, `vim`, and `file` as the practical's
appendix shows, and run the next commands in your own terminal.

## 2. Get the files

In the container:

```bash
cd ~/Downloads
git clone https://github.com/angelborroy/cryptography-2026-2027-labs.git crypto-lab
cd crypto-lab/week-01/triage
```

Expected: `Cloning into 'crypto-lab'...` and no error. If you already cloned
the repository, run `cd ~/Downloads/crypto-lab` and `git pull` instead.

Without Git, click **Code**, then **Download ZIP** on the repository page in
GitHub. The browser saves the ZIP in `Downloads`. Then, in the container:

```bash
cd ~/Downloads
python3 -m zipfile -e cryptography-2026-2027-labs-main.zip .
mv cryptography-2026-2027-labs-main crypto-lab
cd crypto-lab/week-01/triage
```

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
README. The commands only read the supplied files. For a clean start, run
`git restore .` from the `triage` folder: it puts back every changed file.
