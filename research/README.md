# Research guide

The [editor's note](../frontmatter/editors-note.tex), [family register](../appendices/family.tex) and [selected chronology](../appendices/chronology.tex) are part of the reader's edition.
The files below preserve the fuller evidence, working hypotheses and unresolved leads.

- [First husband](lighthall.md) lists names, places, dates, quotations and records to check.
- [Other accounts](sources.md) separates the family genealogy, county history and obituary from Clarissa's narrative.
- [Religious parallels](religious-parallels.csv) records selected identifications and leads. Use the printed page and phrase together. Several passages combine sources. A match establishes shared wording, not which edition Clarissa read.
- [KJV candidates](kjv-candidates.csv) is a much broader machine-generated concordance for the current transcription. It includes false positives and overlapping passages. It is unsuitable for calculating the proportion quoted without review.

## Reproducing the concordance

Run from the repository root with Python 3 and the [King James text in JSON](https://raw.githubusercontent.com/thiagobodruk/bible/master/json/en_kjv.json) downloaded locally. The comparison file used here has SHA-256 `f627b3c24a617013a4514ab24b6dd1bb305b09af237994c018f74cb9c7e71f41`. This electronic text is a search aid. Check historical editions when a difference matters.

```sh
python3 research/find_parallels.py /path/to/en_kjv.json > research/kjv-candidates.csv
```

The concordance and [plain text export](export_text.py) follow the inputs in
[body.tex](../body.tex) and check for all 107 markers in order. Both remove
editorial notes and family labels. The text export includes headings, the
title, gap notices and `[?]` for tentative readings. The concordance omits
those elements and compares lowercase runs of English letters. The word column starts at one on each printed page. Each row extends a shared sequence of at least six tokens as far as possible within one verse and page. Punctuation and case are ignored. Apostrophes divide tokens. Different verses can match the same words. A match can span a sentence boundary. Shorter quotations, variants and paraphrases require additional work.

For example, the consecutive matches to Psalm 48 on page 14 make a stronger case than the shorter parallels to other psalms. Page 31 has a recognizable paraphrase of Hebrews 13:2 even though it produces no six-word match there.

## Local working files

The loan PDF, family documents, scans and generated OCR stay local. The original loan PDF has a cover sheet, followed by scanned openings. PDF sheet 46 shows both 88 and 89. See [open review items](../REVIEW.md) for confirmed gaps.

The 54-sheet loan PDF used for this transcription has SHA-256 `7422bb92b608d75cda537bac09417e96b11c225a6a00dcd46db97e0745222ed1`.
The cover identifies Florida State University Interlibrary Loan Services. Sheet 2 shows the Yale Divinity Library stamp and the 1854 imprint.
### Preparation of the page images

The editor recalls removing the page crops in a working copy of the loan PDF,
exporting JPEGs and stacking the images as layers in Adobe Photoshop for
alignment. A guide numbered 1 through 51 supplied line positions. The editor
also recalls likely using rulers and guides, but the exact settings are unknown.
The guide (`clarissa_0000_*.jpg`) is an alignment aid, excluded from the 102
page images and from OCR. Its numbers are not printed line references.

The loan PDF is the source for checking the image boundaries and order.
The aligned JPEGs are working derivatives of the same scan. Agreement between
them and the PDF does not constitute evidence from a second physical copy.
Use the final number in a JPEG filename for the printed page. The preceding
four digits give the export sequence. After checking the printed number and
adjacent images, we renamed `clarissa_0033_Layer 34 copy.jpg` to
`clarissa_0033_34.jpg`. The SHA-256 before and after the rename was
`996c1c339a271ceef4f889a6c76e13df8a0aa65ae756e3115bfea0467d749344`.

### Transcription and OCR

The last manual draft (commit `58ad793`) ends on p. 13 with “for Jesus was despised and spit upon.”
Commit `26072af` completed that page and corrected several readings. Earlier pages also received individual corrections.

The local file `pages/SEARCH-OCR.txt` contains a rough Tesseract 5.3.4 English pass (single text block per image) over the 102 individual page JPEGs, excluding the alignment guide. It is for finding passages only. Check the printed number and the original words on the image before citing them. Expect severe errors. `pages/OCR-KJV-candidates.csv` uses this raw text and the same matching rules.

```sh
python3 research/build_ocr.py
python3 research/find_parallels.py /path/to/en_kjv.json --ocr > pages/OCR-KJV-candidates.csv
```
