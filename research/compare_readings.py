"""Compare independent page transcripts or the local OCR with the clean edition."""

import argparse
import csv
import difflib
import re
import sys
from collections import defaultdict
from pathlib import Path

from export_text import export
from find_parallels import ocr


def edition_pages():
    sections = re.split(r"^\[PAGE (\d+)\]$", export(), flags=re.M)
    return {int(p): text.strip() for p, text in zip(sections[1::2], sections[2::2])
            if int(p) >= 3 and not text.strip().startswith("[Printed page ")}


def read_pages(files, pages):
    if not files:
        lines = defaultdict(list)
        for page, line in ocr():
            if page in pages:
                lines[page].append(line)
        if lines.keys() != pages.keys():
            raise ValueError("OCR coverage differs from the available text pages")
        return {n: "\n".join(lines[n]) for n in lines}

    readings = {}
    for path in files:
        if not path.stem.isdecimal() or int(path.stem) not in pages:
            raise ValueError(f"Expected a printed text page such as 009.txt, got {path}")
        n = int(path.stem)
        if n in readings:
            raise ValueError(f"Duplicate reading for page {n}")
        readings[n] = path.read_text(encoding="utf-8-sig").strip()
        if not readings[n]:
            raise ValueError(f"Empty reading for page {n}")
    return readings


def word_distance(a, b):
    """Levenshtein distance with one row of storage. Tokens are whole words."""
    previous = list(range(len(b) + 1))
    for i, word in enumerate(a, 1):
        row = [i]
        for j, other in enumerate(b, 1):
            row.append(min(previous[j] + 1, row[-1] + 1, previous[j-1] + (word != other)))
        previous = row
    return previous[-1]


def differences(page, text, reading):
    # Keep punctuation and case for inspection even when the word counts agree.
    tokens = r"\w+|[^\s\w]"
    a, b = re.findall(tokens, text), re.findall(tokens, reading)
    for op, i, j, k, end in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            yield (page, i+1, " ".join(a[max(0, i-5):i]), " ".join(a[i:j]),
                   " ".join(b[k:end]), " ".join(a[j:j+5]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ocr", action="store_true", help="use pages/SEARCH-OCR.txt")
    parser.add_argument("files", nargs="*", type=Path, help="one file per page, e.g. 009.txt")
    args = parser.parse_args()
    if args.ocr == bool(args.files):
        parser.error("provide either --ocr or numbered text files")
    pages = edition_pages()
    readings = read_pages(args.files, pages)
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("page", "edition_token", "before", "edition", "other_reading", "after"))
    edits = words = 0
    for n in sorted(readings):
        out.writerows(differences(n, pages[n], readings[n]))
        a, b = (re.findall("[a-z]+", t.lower()) for t in (pages[n], readings[n]))
        words += len(a)
        edits += word_distance(a, b)
    print(f"{len(readings)} pages, {edits} word edits / {words} edition words "
          f"({edits/words:.2%})", file=sys.stderr)


if __name__ == "__main__":
    main()
