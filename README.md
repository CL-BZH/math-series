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
`book/essentials.tex`. Published so far, all drafted (the state of each
book and volume is in [`ROADMAP.md`](ROADMAP.md)):

1. [Real Analysis: Essentials](https://github.com/CL-BZH/real-analysis/releases/download/latest/Real_Analysis_Essentials.pdf)
2. [Linear and Multilinear Algebra: Essentials](https://github.com/CL-BZH/linear-algebra/releases/download/latest/Linear_Algebra_Essentials.pdf)
3. [Topology: Essentials](https://github.com/CL-BZH/topology/releases/download/latest/Topology_Essentials.pdf)
4. [Advanced Calculus for Machine Learning: Essentials](https://github.com/CL-BZH/advanced-calculus-for-ml/releases/download/latest/Advanced_Calculus_for_Machine_Learning_Essentials.pdf)
5. [Measure Theory: Essentials](https://github.com/CL-BZH/measure-theory/releases/download/latest/Measure_Theory_Essentials.pdf)
6. [Complex Analysis: Essentials](https://github.com/CL-BZH/complex-analysis/releases/download/latest/Complex_Analysis_Essentials.pdf)
7. [Functional Analysis: Essentials](https://github.com/CL-BZH/functional-analysis/releases/download/latest/Functional_Analysis_Essentials.pdf)
8. [Distribution Theory: Essentials](https://github.com/CL-BZH/distribution-theory/releases/download/latest/Distribution_Theory_Essentials.pdf)
9. [Differential Geometry: Essentials](https://github.com/CL-BZH/differential-geometry/releases/download/latest/Differential_Geometry_Essentials.pdf)
10. [Probability for Machine Learning: Essentials](https://github.com/CL-BZH/probability/releases/download/latest/Probability_for_Machine_Learning_Essentials.pdf)
11. [Convex Optimization: Essentials](https://github.com/CL-BZH/convex-optimization/releases/download/latest/Convex_Optimization_Essentials.pdf)

The all-in-one volume, which binds the eleven, is published as [Essentials_All_in_One.pdf](https://github.com/CL-BZH/math-series/releases/download/latest/Essentials_All_in_One.pdf).

## Building the all-in-one volume

```sh
cd allinone
make            # fetch the published volumes, then build main.pdf
make offline    # use the PDFs already in allinone/pdfs/
```

A book whose Essentials are not published yet appears in the table of
contents as "not yet available".
