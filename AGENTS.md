# Working on The Life of Mrs. Clarissa Lighthall (1854)

Read [Editorial practice](EDITORIAL.md) before transcribing, reviewing or annotating.
The primary deliverable is searchable text faithful to the printed book. The central
research question is whether any passage identifies or helps identify Clarissa's
husband. Preserve evidence that challenges a proposed identification.

## Working on a page

1. Check Git status and the input order in body.tex. Respect concurrent
   edits from the author and Overleaf. Read settings.tex before changing markup.
2. Locate the scan in pages/ by printed page number. Verify the image itself,
   including neighboring pages for continuity. The file sequence differs from
   printed pagination. Keep scans intact. Use temporary crops outside the repo.
3. For a fresh reading, inspect the image before consulting earlier readings or
   likely quotation sources. Compare letterforms elsewhere on the page. For a
   blind check use a fresh context with no prior transcript of the target passage.
   Never describe a second look in the same context as independent verification.
4. Edit the matching source in frontmatter/ (pp. 1–4) or transcription/
   (pp. 5–107). Keep body.tex as an ordered list of inputs. Keep one sentence per source line
   except at page boundaries. Use blank lines for paragraphs and preserve
   LaTeX spacing across lines. Keep the existing page marker on its own line,
   e.g. `\markpage%% PAGE 14`. Check the adjoining text for omissions or repeats.
5. Compare against the image line by line, including small words, punctuation,
   names and numbers. Record unresolved readings in REVIEW.md. For each
   restoration of the printed text, log the page, previous transcript and new
   reading there and leave it open for independent review. Distinguish
   transcription, image check, independent review and annotation in reports.
6. Research after transcription. Keep editorial material separable for text
   analysis. Never treat an imported footnote or earlier suggestion as proof.
7. Review the diff and run `git diff --check`. For TeX changes compile main.tex
   and clean.tex if tooling is available and check for new errors. Report skipped checks.

## Version control

- Use master for routine accepted work. Use a topic branch for experimental
  automation, broad reformatting or changes to the edition's markup.
- Commit and push each completed printed page separately when working through
  the book. Example subject: `Transcribe printed page 14`. Include related review
  entries. Identify partial work and open questions accurately. Keep later
  corrections, research and tooling in separately described commits.
- Stage only intended changes. Exclude build products, crops, private notes,
  account exports and unrelated edits. Keep private research out of commit messages.
- Check the upstream branch before pushing. If it has diverged, preserve both
  histories and report the conflict. Never force-push or rewrite shared history.
- Run Git pushes as standalone commands so a saved approval can match.
  Use `git -C <absolute-repository-path> push origin master`, substituting
  the output of `git rev-parse --show-toplevel`. Keep staging and commits
  separate from pushes. For a page-only commit, use the same Git directory
  option and the relevant file, e.g.
  `commit --only transcription/pp050-059.tex -m "Transcribe printed page 54"`.

## Search and research

See [the research guide](research/README.md) for the source excerpts,
identity evidence, religious reference register and reproducible concordance.
Use the local OCR only to locate passages. Update the register and regenerate
the edition concordance after each batch, keeping generated changes separate
from page commits. Keep one marker for every printed position.
Replace a gap notice with the verified text under its existing marker when
a missing page becomes available. Update REVIEW.md and the editor's note.
