"""Build a local finding aid from individual page images. Requires Tesseract 5."""
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PAGES = Path(__file__).resolve().parents[1] / "pages"


def recognize(path):
    result = subprocess.run(
        ["tesseract", str(path), "stdout", "-l", "eng", "--psm", "6"],
        env={**os.environ, "OMP_THREAD_LIMIT": "1"},
        check=True, capture_output=True, encoding="utf8",
    )
    return re.sub(r"(?<=[a-z])- *\n *(?=[a-z])", "", result.stdout)


def main():
    scans = {}
    for path in PAGES.glob("clarissa_*.jpg"):
        if path.name.startswith("clarissa_0000_"):
            continue
        match = re.fullmatch(r"clarissa_\d+_(?:Layer )?(\d+)(?: copy)?\.jpg", path.name)
        if not match:
            raise ValueError(f"Check printed number for {path.name}")
        page = int(match[1])
        if page in scans or not 1 <= page <= 107:
            raise ValueError(f"Check duplicate or unexpected page {page}")
        scans[page] = path
    missing = set(range(1, 108)) - scans.keys()
    if not missing <= {2, 54, 55, 90, 91}:
        raise ValueError(f"Unexpected inventory. Missing pages: {sorted(missing)}")
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = dict(zip(scans, pool.map(recognize, scans.values())))
    with (PAGES / "SEARCH-OCR.txt").open("w", encoding="utf8") as out:
        print("UNCORRECTED OCR — SEARCH AID ONLY. Expect omissions, false matches and spelling errors. Check every result against the image.\n", file=out)
        for page in range(1, 108):
            print(f"\n=== PRINTED PAGE {page} ===", file=out)
            print(results.get(page, "[Blank in edition]" if page == 2 else "[Absent from loan scan]"), file=out)


if __name__ == "__main__":
    main()
