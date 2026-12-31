# Writing the Essentials of a book

1. Copy `essentials.tex` to the book's `tex/` directory (do not edit the
   copy: change this canonical file and copy it again, so that every
   volume looks alike).
2. Create `book/essentials.tex` (see the Measure Theory repository for an
   example): `\usepackage{xr-hyper}` before the book's packages,
   `\input` the book's packages and style, then `tex/essentials`, and
   `\externaldocument[book-]{main}`; one `\input{essentials/NN-...}` per
   chapter.
3. Add `make essentials` to `book/Makefile` (after `all`), and a compile
   step plus `cp book/essentials.pdf out/<Title>_Essentials.pdf` to the
   book's workflow, so that the volume is published in the `latest`
   release.
4. Propose the stars with `python3 tools/citations.py PATH/TO/BOOK-REPO`
   (build the book first), then adjust them by hand and against the
   reference texts that treat the topic, English and French: write a
   `tools/terms/<topic>.py` module (domains with their markers, and one
   bilingual pattern per result) and run `tools/standard_terms.py <topic>
   TEXT_DIRS --essentials PATH`. A result named in most of the texts is
   standard; one named in a few is specialised, unless the book itself
   builds on it. The texts are listed in
   `SOURCES.md`.

## Rules

- One chapter of Essentials per chapter of the book, opened by
  `\esschapter{chapter label}{title}{what to retain, in one or two
  sentences}`, in one column.
- Boxes take the stars and the label of the book result they restate:
  `\begin{essthm}[stars]{Title}{label}`. `essdef` (definitions), `essthm`
  (results), `essex` (examples), `essproof` (the idea of a proof worth
  knowing, a few sentences), `essmethod[stars]{what it does}` (numbered
  `steps`); then one `esspitfall` and one `essexercises` box per chapter.
- Every box is readable on its own, in full sentences: it states its
  setting and all its hypotheses. The book reference in the corner is a
  pointer, never a prerequisite. A proof box states its setting too, and
  follows the steps of the proof in the book.
- A box is not packed: one idea per paragraph, each step of a proof in a
  paragraph of its own, conditions as a list, the main formula displayed.
- A pitfall gives the counterexample itself; an exercise line says what
  the exercise shows.
- Stars: 3 core (statement by heart, and the proof idea if a box gives
  it; at most about a quarter of the boxes), 2 working knowledge,
  1 recognize, 0 reference.
- Nothing that is not in the book, and nothing copied from textbooks.

## The companion books

`series.tex` holds the titles of the books of the series as links to their
PDF files (`\topobook{}`, `\linalgbook{}`, ...) and the addresses of the
repositories. It is the same file in every book, in `tex/` (or
`book/preamble/`). Each book has a page "The companion books"
(`book/frontmatter/companions.tex`), to which every prerequisites box
points. A new book of the series is added here first.
