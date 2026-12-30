# Cryptography 2026-2027: lab files

Student files for the practicals of the Cryptography course at Universidad San
Jorge. Each practical has its own folder (`week-01/`, ...) with a README. The
slides, the lab HTML page, and the deadlines are on the course page in the PDU
([pdu.usj.es](https://pdu.usj.es/course/view.php?id=26141)).

All files are invented for teaching. They contain no real records, credentials,
or keys.

## Get the files

The first practical shows how to start the lab container (Docker) and install
Git; [week-01/README.md](week-01/README.md) has the same steps. Then, in the
container:

```bash
cd ~/Downloads
git clone https://github.com/angelborroy/cryptography-2026-2027-labs.git crypto-lab
cd crypto-lab
ls
```

Expected: `LICENSE  README.md  week-01`, and one more `week-XX` folder for each
new practical.

If `git clone` does not work, download the ZIP instead: on this page, click
**Code**, then **Download ZIP**. The browser saves
`cryptography-2026-2027-labs-main.zip` in `Downloads`. Do not unzip it
yourself: on Windows, "Extract All" puts a folder inside a folder. Then follow
section 3 of [week-01/README.md](week-01/README.md): it checks the ZIP name with
`ls`, handles a ZIP that Safari already unzipped, and unzips it into
`crypto-lab`.

## Get the files of a new practical

New folders are added during the course. Start the container on your computer
with `docker start -ai crypto-lab`. Then, in the container:

```bash
cd ~/Downloads/crypto-lab
git pull
```

Expected: a list of new files, or `Already up to date.` If Git says your local
changes would be overwritten, it lists the files that block the update. Save a
copy of each listed file, put back only those files, and pull. For example, if
Git lists `week-01/triage/encode.py`:

```bash
cp week-01/triage/encode.py ~/Downloads/encode-backup.py &&
git restore week-01/triage/encode.py &&
git pull
```

Your version stays in `~/Downloads/encode-backup.py`: copy back from it only
what you still need. If you used the ZIP,
download it again and replace the folder, as the slide "If you used the ZIP:
replace the folder" of the first practical shows.

## License

MIT License. See [LICENSE](LICENSE).
