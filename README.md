# Cryptography 2026-2027: lab files

Student files for the practicals of the Cryptography course at Universidad San
Jorge. Each practical has its own folder (`week-01/`, ...) with a README. The
slides, the lab HTML page, and the deadlines are on the course page in the PDU
([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)).

All files are invented for teaching. They contain no real records, credentials,
or keys.

## Get the files

The first practical shows how to start the lab container (Docker) and install
Git. Then, in the container:

```bash
cd ~/Downloads
git clone https://github.com/angelborroy/cryptography-2026-2027-labs.git crypto-lab
cd crypto-lab
ls
```

Expected: one folder per practical, for example `week-01`.

Without Git, download the ZIP instead: on this page, click **Code**, then
**Download ZIP**. The browser saves `cryptography-2026-2027-labs-main.zip` in
`Downloads`. Extract it and rename the folder to `crypto-lab`:

```bash
cd ~/Downloads
python3 -m zipfile -e cryptography-2026-2027-labs-main.zip .
mv cryptography-2026-2027-labs-main crypto-lab
```

## Get the files of a new practical

New folders are added during the course. From the `crypto-lab` folder:

```bash
git pull
```

Expected: a list of new files, or `Already up to date.` If Git says your local
changes would be overwritten, copy the files that you changed to another
folder, run `git restore .`, and run `git pull` again. If you used the ZIP,
download it again.

## License

MIT License. See [LICENSE](LICENSE).
