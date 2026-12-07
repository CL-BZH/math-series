# The Essentials of the Series

Revision volumes for the maths book series of
[CL-BZH](https://github.com/CL-BZH): for each book, what to retain
(definitions, statements, methods, proofs worth knowing, classic examples,
pitfalls and typical exercises), rated by stars from 0 to 3, without the
full proofs. Every box can be read on its own and points to the result in
the book.

This repository holds:

- [`ROADMAP.md`](ROADMAP.md): the books of the series, what each builds
  on, the reading order and the status of each book and of its Essentials;
- `allinone/`: the all-in-one volume, which binds the published Essentials
  volumes of all the books after a map of the series;
- `template/`: the LaTeX layout shared by all Essentials volumes, and the
  writing rules;
- [`SOURCES.md`](SOURCES.md): the reference texts used to calibrate the
  stars, by book of the series;
- `tools/`: `citations.py`, which proposes star ratings from how often each
  result is cited in a book and its solutions, `standard_terms.py`, which
  counts how many reference texts name each standard result, and
  `assemble.py`, which fetches the published volumes for the all-in-one.

Each book publishes its own Essentials volume
(`<Title>_Essentials.pdf`) in its rolling `latest` release, built from
`book/essentials.tex`. Published so far:

- [Measure Theory: Essentials](https://github.com/CL-BZH/measure-theory/releases/download/latest/Measure_Theory_Essentials.pdf)
  (pilot, drafted)

## Building the all-in-one volume

```sh
cd allinone
make            # fetch the published volumes, then build main.pdf
make offline    # use the PDFs already in allinone/pdfs/
```

A book whose Essentials are not published yet appears in the table of
contents as "not yet available".
