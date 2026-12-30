# Files for "1. Practical: Plaintext or Protected?"

The practical slides and the lab HTML page are on the course page in the PDU
([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)). The slides contain
the complete lesson; copy commands from the lab HTML page, not from the PDF.
All files are invented for teaching. You need no extra Python packages.

This folder contains:

- `triage/triage.py`: the script that measures the files;
- `triage/encode.py`: a short hexadecimal and Base64 example that you edit with `vi`;
- `triage/pwnbox_task.py`: the block of the optional Pwnbox part (Pwnbox is a
  Linux computer from Hack The Box that runs in your browser), saved as a program;
- `triage/artifacts/`: seven invented files to inspect;
- `selfcheck/nonce_reuse.py`: a toy program for one self-check question of the
  unit exercises;
- `python-basics/`: an optional Python practice for after class. It has its own
  README with all the steps, and `PYTHON.md`, a short Python reference.

## 1. Before the first practical: install Docker Desktop

Do this at home: it downloads several hundred megabytes. Docker Desktop runs
the lab container, a small Linux system, on your computer. It is free for
personal and educational use.

- Windows 10 (22H2) or 11 (23H2 or later), 8 GB of memory: run the
  [Windows installer](https://docs.docker.com/desktop/setup/install/windows-install/)
  and keep the default per-user installation. It needs administrator rights only
  once, the first time Windows turns on WSL 2. Choose WSL 2 as the backend.
- macOS (one of the three latest versions), 4 GB of memory: download the
  [version for your chip](https://docs.docker.com/desktop/setup/install/mac-install/)
  (Apple menu, About This Mac / Acerca de este Mac) and drag Docker to
  Applications.

Open Docker Desktop, accept the terms, and choose Skip when it asks for an
account. Then, in PowerShell (Windows) or Terminal (macOS):

```bash
docker run --rm hello-world
```

Expected: `Hello from Docker!` among the first lines. If Docker says that
virtualization is off, write to the instructor through the PDU. For other
errors, see the slide "If a Docker command does not work" of the practical.

## 2. Start the lab container

Run this once, on your computer, from any folder:

```bash
docker run -it --name crypto-lab -v "$HOME/Downloads:/root/Downloads" -w /root/Downloads python:3.12-slim bash
```

Expected: the first time, `Unable to find image ... locally` and download lines
(this is normal), then the prompt `root@...:~/Downloads#`. If macOS asks to let
Docker use your Downloads folder, click Allow. Explorer and Finder may show
`Downloads` as `Descargas` on a Spanish system: keep `Downloads` in the command.
If you see `Cannot connect to the Docker daemon`, start Docker Desktop and wait
until it is running. If the name is already in use, run
`docker start -ai crypto-lab`.

Run this once, in the container:

```bash
apt-get update
apt-get install -y git vim file
git --version
python3 --version
```

Expected: download lines, then `git version 2.` and `Python 3.12.`, each
followed by more numbers. Lines with `debconf` or
`warning` are normal; only a line that starts with `E:` is an error. If you see
`Temporary failure resolving`, check your network connection and run the
block again.

Type `exit` to leave. Next time, run `docker start -ai crypto-lab`. Without
Docker, install Python 3.9 or later, Git 2.34 or later, `vim`, and `file`, as
the practical's appendix shows, and run the next commands in your own terminal.

## 3. Get the files

In the container:

```bash
cd ~/Downloads
git clone https://github.com/angelborroy/cryptography-2026-2027-labs.git crypto-lab
cd crypto-lab/week-01/triage
```

Expected: `Cloning into 'crypto-lab'...` and no error. If you already cloned
the repository, run `cd ~/Downloads/crypto-lab`, `git pull`, and
`cd week-01/triage` instead.

If `git clone` does not work, open
[github.com/angelborroy/cryptography-2026-2027-labs](https://github.com/angelborroy/cryptography-2026-2027-labs),
click **Code**, then **Download ZIP**. Do not unzip it yourself: on Windows,
"Extract All" puts a folder inside a folder. In the container, check what is
in `Downloads`:

```bash
cd ~/Downloads
ls
```

Expected: `cryptography-2026-2027-labs-main.zip` among the names.

- If the name ends in `(1).zip`, rename it:
  `mv "cryptography-2026-2027-labs-main (1).zip" cryptography-2026-2027-labs-main.zip`.
- If you see `crypto-lab`, you already have the files: run
  `cd crypto-lab/week-01/triage` and go to section 4.
- If you see the folder `cryptography-2026-2027-labs-main`, Safari already
  unzipped it: run
  `mv cryptography-2026-2027-labs-main crypto-lab && cd crypto-lab/week-01/triage`
  and go to section 4.

Otherwise, unzip it:

```bash
python3 -m zipfile -e cryptography-2026-2027-labs-main.zip . &&
rm cryptography-2026-2027-labs-main.zip &&
mv cryptography-2026-2027-labs-main crypto-lab &&
cd crypto-lab/week-01/triage
```

Expected: no error, and the terminal is in `triage`. `rm` deletes the ZIP, so a
later download keeps the same name. If you see `No such file or directory`, the
ZIP is not in `Downloads`: nothing has changed. Wait for the download to end,
then run `ls` again.

## 4. Run the two programs

From `~/Downloads/crypto-lab/week-01/triage`:

```bash
python3 triage.py
python3 pwnbox_task.py
```

Expected: a seven-row measurement table, then four lines. The first of the four
lines is `Safe task: PASS`. If you see `No such file`, run
`cd ~/Downloads/crypto-lab/week-01/triage` and try again.

## 5. Sign in to Hack The Box

The practical asks you to check your Hack The Box (HTB) Enterprise access, in
the browser of your computer:

1. The first time, open the invitation email from Hack The Box in your
   university mailbox. If it is not there, look in the junk folder (Correo no
   deseado). Click Accept and set your own HTB password: do not reuse your
   university password. If the invitation has expired, ask the instructor
   through the PDU to send it again.
2. Later, open [enterprise.hackthebox.com](https://enterprise.hackthebox.com)
   (also on the course page in the PDU) and sign in with your university email
   address and that HTB password.

If you cannot sign in, write to the instructor through the PDU. The Pwnbox task
of the practical is optional.

## 6. What you keep and what you submit

You do not submit the practical results or the Python practice; keep them for
the next class and for the exam. What you submit for this topic is its exercise
set, on the course page in the PDU.

## 7. Start again from clean files

Most commands only read the files. Some Git and vi steps change or create a
file on purpose. For a clean start, in the container:

```bash
cd ~/Downloads/crypto-lab/week-01/triage
git restore .
git status --short
```

Expected: no output from `git status --short`, unless you created new files.
It puts back every changed file in `triage`. If you used the ZIP, `git restore`
does not work: download the ZIP again and replace the folder, as the practical
slides show.
