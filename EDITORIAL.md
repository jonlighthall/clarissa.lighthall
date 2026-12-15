# Editorial practice

This edition preserves the language of the 1854 printing for reading, search
and analysis. The printed copy is the authority for wording. It cannot by
itself establish who introduced a particular spelling or error.

## Text and corrections

- Retain spelling, grammar, punctuation, capitalization, abbreviations, repeated
  words and variant quotations. Retain meaningful emphasis, headings, paragraph
  divisions and verse lines. Omit running furniture and incidental line wraps.
- Join words split only to fit a line. Retain lexical hyphens. For a word split
  across pages, keep the searchable word whole on the starting page, put the
  marker immediately after the word and record the exact split in a TeX comment.
  Flag ambiguous hyphens for review.
- If the transcription differs from clear print, restore the printed reading.
  Record the previous and restored readings by page in [REVIEW.md](REVIEW.md)
  for independent review. Commit the log with the correction. A typing slip
  needs no printed editorial note.
- If the print itself appears erroneous, retain it. This general policy takes
  the place of repeated [sic] labels. Where understanding or identification
  depends on it, give a suggested reading and evidence in an editorial note.
- If the image is unclear, log the passage and alternatives in REVIEW.md.
  Identify tentative words with an adjacent LaTeX comment and a visible
  editorial qualification in the draft. Use `[illegible]` for unreadable text.
  Never fill gaps from memory, a Bible verse or a plausible family narrative.
  Distinguish unavailable pages from confirmed blank pages.
- For analysis, exclude editorial additions, markup and uncertainty placeholders
  from authorial word counts. Retain page references. Keep any normalized search
  forms separate from the transcription.

These conventions draw on the [National Archives transcription guidance](https://www.archives.gov/citizen-archivist/transcribe/tips)
and the [TEI distinction between printed and corrected readings](https://tei-c.org/release/doc/tei-p5-doc/en/html/ref-sic.html).

## Annotations

Use `\ednote{...}` for a numbered marginal note about a specific passage.
For recurring identifications, use `\personnote{hiram}` or another key in
[notes/people.tex](notes/people.tex). Each italic label links to the family
register, where the evidence and any conflicting dates belong. Qualify
a doubtful identification even in the short label. Give page-specific
evidence in a separate note if the identification is less certain here.

Place `\readingnote{...}` immediately after a doubtful printed reading.
Keep the proposed words in the text. The clean edition prints only a raised
`[?]` in place of the explanation. Retain each gap notice in both editions.
Keep editorial words inside these commands so they stay out of the searchable
text. Do not place any of Clarissa's own references inside a note, even if the
reference seems incorrect.

Give enough context at the first relevant
mention on each printed page for someone arriving from a search. Avoid notes
on every pronoun. Cite evidence with stable record identifiers or bibliographic
details and page or verse locators. Distinguish explicit facts, calculations,
inferences and unresolved alternatives.

1. **Family and identity.** Track direct and indirect clues about Clarissa's
   husband, including unnamed relations, children, households, associates,
   occupations, travel and changes in marital status. For each lead record the
   exact wording, printed page, proposed connection, competing explanations
   and corroborating or conflicting evidence in a research log when needed.
   Distinguish a husband from a child's father unless evidence connects them.
   Check who is speaking and whether a family term is figurative or quoted.
2. **Time.** Annotate ages, durations and relative dates with the event,
   anchor, calculation and defensible interval. Someone aged twelve is between
   their twelfth and thirteenth birthdays. Preserve uncertainty in the anchor.
3. **Place.** Preserve printed names. Identify historical jurisdiction, modern
   equivalent and evidence where possible. Keep ambiguous locations distinct.
   Record map-ready place names and page references for later reconciliation.
4. **Religious sources.** Identify the exact span of a quotation, variant,
   paraphrase or possible allusion. Check actual wording in identified editions,
   including the King James Bible, hymns, sermons and devotional works available
   by 1854. Cite the matching passage and explain significant differences.
   Distinguish shared biblical language from evidence for a particular source.
   A passage without a known parallel remains unattributed.

Treat family trees and personal notes as leads. Cite underlying records where
available. Keep private material and information about living people out of
published annotations unless specifically approved.
