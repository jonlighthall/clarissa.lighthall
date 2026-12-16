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

## Checking a second reading

The [clean export](export_text.py) reads the LaTeX transcription in the order
listed in `body.tex`. It removes the editorial apparatus, expands the supported
typography into plain text and keeps headings, page labels, gap notices and
uncertainty markers. It never reads the OCR file. The [comparison tool](compare_readings.py)
uses that same export in memory. It does not edit the transcription or call a model.

1. Try printed pages 9, 12, 34, 70 and 85. Use a fresh session per page for
   the strongest separation. For a batch, attach the numbered images together
   in a fresh session and list the expected filenames above the
   [blind prompt](blind-reading.txt). Record which pages shared a session.
   Keep the repository, OCR, review log, other readings and possible quotation
   sources out of the session. Record the model and version, date, image names,
   settings and prompt separately.
2. Preserve each first response. Check for a complete transcription of every
   requested page, including its last line. Save one UTF-8 text file per image
   in a local directory such as `build/reader-b/`, keeping the three-digit page
   number (`012.jpg` becomes `012.txt`). If the reader replies in chat, keep
   the full reply separately and copy the text between each pair of
   `[PAGE 012]` and `[END PAGE 012]` labels into its own file. Exclude the
   labels from comparison. Retry missing or truncated pages individually.
   The comparison tool checks only the files supplied to it. Use a different
   directory for each reader. Run either command below from the repository root
   after creating `build/`. The second command compares the original Tesseract
   output on all available text pages and needs no model responses.

```sh
python3 research/compare_readings.py build/reader-b/*.txt > build/reader-b.csv
python3 research/compare_readings.py --ocr > build/ocr-differences.csv
```

3. Use the CSV to find discrepancies in context. The token position starts at
   one on each printed page and counts punctuation. Ignore spacing introduced
   around punctuation by the report. The comparison ignores whitespace, so
   check paragraph divisions, verse lines and page joins visually. Compare
   edge fragments to the edition's convention for words split across pages.
4. Read the image before deciding either reading is right. A third reader can
   examine a difficult passage blind before seeing the alternatives. Record
   the image evidence and decision in [REVIEW.md](../REVIEW.md). Keep unresolved
   readings open. Also check samples of agreement and all names, dates,
   numbers and references to the husband. Readers can share the same error.

The summary counts the minimum insertions, deletions and substitutions between
the two sequences of lowercase English letter runs on each page. It divides
their sum by the number of such tokens in the edition. It omits pp. 1–2 and
the four missing pages. This measure ignores case, punctuation and numerals.
It measures disagreement with the working edition, which can itself be wrong.

### Review order after the five-page pilot

Aim for one additional reading of each available text page. The pilot covered
five of 101 pages in the preface and narrative. The [review log](../REVIEW.md)
records which passages still need attention. Keep the priorities below out of
reader prompts so that the reader has no suggested names or readings.

| Batch | Printed pages | What to check after saving the reading |
| --- | --- | --- |
| 1 | 32, 33, 35, 36, 39 | Both uses of Lighthall, the debt, death and marriage dates, Jerusalem, William and the in-laws. |
| 2 | 30, 31, 42, 63, 81 | Births, the brother, farm purchase, Lorenzo, the boys' ages and the child's death. |
| 3 | 37, 38, 40, 65, 80 | Land and creditors, the July date, the possible newspaper notice and the children's placement. |
| 4 | 16, 46, 49, 53, 106 | Open readings involving punctuation, damaged type or a clipped line. A better image may be needed. |
| 5 | 7, 8, 10, 11, 76 | Earlier restorations and the faded lines around the verse on p. 76. |
| 6 | 3, 4, 5, 6, 13 | Preface, birth account and transition between the early transcription and the later pass. |
| 7 | 47, 61, 66, 73, 77 | Check names, small words and line endings where the local OCR often differs. |
| 8 | 50, 51, 59, 60, 79 | Recollections of the marriage, chronology of family deaths and two accounts of hearing groans. |

Continue in printed order through the remaining 56 text pages. Inspect the
title and imprint separately. Page 2 is blank and pp. 54–55 and 90–91
await scans. See the [identity evidence](lighthall.md) for the reasons to
review particular passages together.

For a comparison of readers, give a second service the same first batch in
a fresh session. Compare both with the same revision before making changes.
Track omissions, silently corrected spellings, punctuation, verse layout and
uncertainty separately. Reserve further readings for disagreements, high
consequence details and occasional samples where readers agree. A clearer
copy is the best next evidence when ink is missing.
