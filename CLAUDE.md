# Build brief: news-image-20261127 entry

Repository: the entry for make.fun bounty `news-image-20261127` (one image summing up the world news of
Friday 27 November 2026). The image is already in the repository as `entry.png` (a 1024x1024 JPEG, 344 KB).
Your job is the program that ships beside it.

## What to build
`main.py` at the repository root, **Python 3.13, standard library only**, writing `entry.png` into the
output directory named by the env var `MAKEFUN_OUTPUT_DIR` (default `/output`, create it if missing).

The program must:
1. locate `entry.png` next to `main.py` (use `os.path.dirname(os.path.abspath(__file__))`, never the cwd),
2. parse the image header enough to prove it is 1024x1024 and either PNG or JPEG, by its first bytes,
3. check the file is at most 1048576 bytes,
4. copy it byte for byte to the output path,
5. print one short line per check (dimensions, format, bytes, output path),
6. exit with status 1 and a clear message if any check fails.

Constraints: standard library only, no network, no randomness or timestamps (two runs must produce
byte-identical files), runtime far under 60 seconds.

## Working method (required)
Say one short sentence about what you are doing before each step, then call the tool.
1. Write `main.py` (version 1: copy + header parse + dimension check).
2. Run it: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`, read the output.
3. Improve it: add the byte-size limit check and the format check, keeping the code clean.
4. Run it again, then run it a second time into a different directory and compare `sha256sum` of both outputs
   to prove the two runs are byte-identical.
5. Commit: `git add -A && git commit -m "entry: 27 November 2026 news card"` and report the commit sha.

Keep `main.py` compact and readable, and revise it at least once before committing. Do not touch `entry.png`,
`LICENSE`, `CLAUDE.md` or `.makefun/`.
