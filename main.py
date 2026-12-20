"""make.fun entry: publish the vanilla-coffee room scent recipe for judging.

Reads line.txt from this file's own directory — never from the caller's
working directory, since the grader may run main.py from anywhere — and
writes it verbatim as entry.txt into MAKEFUN_OUTPUT_DIR (default /output).
Deterministic on every run; every file it leaves behind is mode 0644.
"""

import os
from pathlib import Path


def main():
    # Anchor on this script's own location so the entry text is found
    # regardless of the working directory the grader uses.
    src = Path(__file__).resolve().parent / "line.txt"
    text = src.read_text(encoding="utf-8")
    # The output directory is configurable; fall back to the standard /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    # Copy the text through untouched so the judged entry is byte-identical.
    dest.write_text(text, encoding="utf-8")
    # World-readable, as required for every file left in the output directory.
    dest.chmod(0o644)


if __name__ == "__main__":
    main()
