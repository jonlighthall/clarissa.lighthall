# The Life of Mrs. Clarissa Lighthall

I am transcribing the autobiography of my great-great-great-great-grandmother.

The document is being developed on Overleaf: https://www.overleaf.com/read/fwfcrfcpgznf

## Two editions from one transcription

The [annotated edition](main.tex) includes an editor's note, numbered marginal
notes, linked family identifications, a family register, a chronology and
references. The [clean edition](clean.tex) omits these additions. In Overleaf,
choose either file as the main document. Locally, with TeX Live (including
`tufte-handout`), latexmk and Python 3, run these commands from the repository
root.

```sh
latexmk -pdf -outdir=build main.tex clean.tex
python3 research/export_text.py > build/clean.txt
```

The resulting files are `build/main.pdf`, `build/clean.pdf` and a searchable
UTF-8 transcription in `build/clean.txt`. The text export retains source line
breaks and printed page labels. It omits font styling and running heads.

Cite the bracketed **printed page**, which may span multiple PDF sheets.
Page 2 is blank. The loan scan lacks pp. 54–55 and 90–91. Both clean copies
mark doubtful readings with `[?]` and retain the original spelling and the
book's own biblical references. See [open questions](REVIEW.md) and
[editorial practice](EDITORIAL.md). This working transcription was prepared
with OpenAI Codex assistance and awaits independent proofreading.

## Editing the text

[body.tex](body.tex) lists the source files in reading order. The
[title and blank](frontmatter/title.tex) and [preface](frontmatter/preface.tex)
cover pp. 1–4. The [narrative](transcription/) starts on p. 5. File names
follow printed page numbers, so p. 34 is in
[pp030-039.tex](transcription/pp030-039.tex). The file boundaries have no
chapter significance. Edit the source once for both editions.

The [research guide](research/README.md) describes the religious parallels,
family evidence and concordance. The parallel register includes tentative
matches and is more extensive than the notes printed in the annotated PDF.
