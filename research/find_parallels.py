"""List shared phrases, not attributions. See research/README.md for usage."""

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def source_text():
    """Read the ordered source files, without expanding editorial inputs."""
    parts = []
    for line in (ROOT / "body.tex").read_text(encoding="utf8").splitlines():
        line = line.partition("%")[0].strip()
        if not line:
            continue
        item = re.fullmatch(r"\\input\{([^{}]+)\}", line)
        if not item:
            raise ValueError(f"Unexpected body.tex entry: {line}")
        parts.append((ROOT / (item[1] + ".tex")).read_text(encoding="utf8"))
    text = "".join(parts)
    pages = [int(p) for p in re.findall(r"%%\s*PAGE (\d+)", text)]
    if pages != list(range(1, 108)):
        raise ValueError("Expected printed pages 1 through 107, once each in order")
    return text


def without_notes(text, doubtful=""):
    """Remove editorial material, optionally marking tentative readings."""
    # Notes may span lines and contain a citation, link or italicized title.
    note = r"\\(ednote|personnote|readingnote|footnote)"
    text = re.sub(note + r"\{(?:[^{}]|\{[^{}]*\})*\}",
                  lambda m: doubtful if m[1] == "readingnote" else "", text)
    if re.search(note + r"\b|\\marginnote\b", text):
        raise ValueError("Unparsed editorial note")
    return text


def edition():
    """Yield (printed page, text) pairs for the preface and narrative."""
    page = 0
    text = without_notes(source_text())
    for raw in text.splitlines():
        marker = re.search(r"%%\s*PAGE (\d+)", raw)
        if marker:
            page = int(marker[1])
            continue
        if page < 3:
            continue
        line = raw.partition("%")[0].strip()
        if line.startswith((r"\begin", r"\end", r"\set", r"\newcommand",
                            r"\section", r"\clearpage", r"\par\smallskip")):
            continue
        line = re.sub(r"\\[a-zA-Z]+|[{}]", "", line).replace("\\", "")
        line = line.replace("---", "—").replace("  ", " ").strip()
        if line:
            yield page, line


def ocr():
    page = None
    for line in (ROOT / "pages/SEARCH-OCR.txt").read_text(encoding="utf8").splitlines():
        if line.startswith("=== PRINTED PAGE "):
            page = int(line.split()[3])
        elif page and line.strip():
            yield page, line.strip()


def words(text):
    return re.findall("[a-z]+", text.lower())


def windows(tokens, n):
    for i in range(len(tokens) - n + 1):
        yield i, tuple(tokens[i:i+n])


def matches(source, bible, n):
    # Index the shorter text. Extend each hit to its maximal within-verse span.
    pages = defaultdict(list)
    for page, line in source:
        pages[page].extend(words(line))
    index = defaultdict(list)
    for page, tokens in pages.items():
        for start, key in windows(tokens, n):
            index[key].append((page, start))
    for book in bible:
        for c, chapter in enumerate(book["chapters"], 1):
            for v, verse in enumerate(chapter, 1):
                tokens = words(re.sub(r"\{[^}]*\}", "", verse))
                for j, key in windows(tokens, n):
                    for page, i in index.get(key, ()):
                        body = pages[page]
                        if i and j and body[i-1] == tokens[j-1]:
                            continue
                        size = n
                        while (i+size < len(body) and j+size < len(tokens)
                               and body[i+size] == tokens[j+size]):
                            size += 1
                        yield (page, i+1, size, " ".join(body[i:i+size]),
                               f"{book['name']} {c}:{v}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bible", type=Path)
    parser.add_argument("--ocr", action="store_true")
    parser.add_argument("--minimum", type=int, default=6)
    args = parser.parse_args()
    if args.minimum < 3:
        parser.error("use at least three words")
    bible = json.loads(args.bible.read_text(encoding="utf-8-sig"))
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(("page", "word", "length", "shared_words", "candidate_verse"))
    output.writerows(sorted(matches(ocr() if args.ocr else edition(), bible, args.minimum)))


if __name__ == "__main__":
    main()
