# Roadmap of the series

One repository per topic, for the upper undergraduate and lower graduate
level. Each book cites the others by number instead of proving their
results again. Each book's README marks the status of every chapter:
*drafted* (written, not yet checked by the author) or *reviewed* (checked
by the author).

## The books, in reading order

| # | Book | Repository | Builds on | Book | Essentials |
|---|------|------------|-----------|------|------------|
| 1 | Real Analysis | [real-analysis](https://github.com/CL-BZH/real-analysis) | school algebra and sets | drafted | drafted |
| 2 | Linear and Multilinear Algebra | [linear-algebra](https://github.com/CL-BZH/linear-algebra) | Real Analysis | drafted | drafted |
| 3 | Topology | [topology](https://github.com/CL-BZH/topology) | Real Analysis | drafted | drafted |
| 4 | Advanced Calculus for Machine Learning | [advanced-calculus-for-ml](https://github.com/CL-BZH/advanced-calculus-for-ml) | Real Analysis, Linear Algebra | drafted | drafted |
| 5 | Measure Theory | [measure-theory](https://github.com/CL-BZH/measure-theory) | Real Analysis | drafted | drafted |
| 6 | Complex Analysis | [complex-analysis](https://github.com/CL-BZH/complex-analysis) | Topology, Measure Theory | drafted | drafted |
| 7 | Functional Analysis | [functional-analysis](https://github.com/CL-BZH/functional-analysis) | Topology, Measure Theory | drafted, independently checked | drafted |
| 8 | Distribution Theory | [distribution-theory](https://github.com/CL-BZH/distribution-theory) | Measure Theory | drafted | drafted |
| 9 | Differential Geometry | [differential-geometry](https://github.com/CL-BZH/differential-geometry) | Topology, Linear Algebra (analysis in R^n from Advanced Calculus and Measure Theory) | drafted | drafted |
| 10 | Probability for Machine Learning | [probability](https://github.com/CL-BZH/probability) | Measure Theory (Ch. 13–17), Linear Algebra, Advanced Calculus, Functional Analysis (kernels) | drafted | drafted |
| 11 | Convex Optimization | [convex-optimization](https://github.com/CL-BZH/convex-optimization) | Linear Algebra, Topology, Advanced Calculus (projection, gradient descent, KKT), Measure Theory (conditional expectation, one chapter), Functional Analysis (kernels) | drafted, independently checked | drafted |

```mermaid
graph LR
  RA[Real Analysis] --> LA[Linear Algebra]
  RA --> TOP[Topology]
  RA --> ACML[Advanced Calculus for ML]
  LA --> ACML
  RA --> MT[Measure Theory]
  TOP --> CA[Complex Analysis]
  MT --> CA
  TOP --> FA[Functional Analysis]
  MT --> FA
  MT --> DT[Distribution Theory]
  TOP --> DG[Differential Geometry]
  LA --> DG
  ACML -.-> DG
  MT -.-> DG
  MT --> PR[Probability for ML]
  LA --> PR
  ACML --> PR
  FA -.-> PR
  LA --> CO[Convex Optimization]
  TOP --> CO
  ACML --> CO
  MT -.-> CO
  FA -.-> CO
  PR -.-> CO
```

Dashed arrows: only a few results are used (for Differential Geometry,
analysis results quoted in an appendix; for Probability, reproducing
kernels in the Gaussian process chapter; for Convex Optimization,
conditional expectation, kernels and the distance W1 in its last part).

## Next

- Essentials: all eleven books have drafted and calibrated Essentials
  (Advanced Calculus replacing its cheat sheets, Convex Optimization
  last).
- Essentials: consistency pass done (Dec 2026): every box states its
  setting, a method box in every chapter where the book has a procedure,
  proof boxes in all volumes.
- Books: *Probability for Machine Learning* written (Dec 2026): 18
  chapters from Gaussian structure to diffusion models, with exercises,
  solutions and data-driven figures; Essentials in the all-in-one volume
  with the others.
- Reader's pass done on all ten books (Dec 2026): every chapter read as
  a first-time reader (compressed steps written out, contrasts and
  counterexamples added in unnumbered boxes so that results keep their
  numbers, figures on the page of their text, citations by title and
  page), each Essentials volume checked against its book, and
  every cross-book citation checked.
- Books: *Convex Optimization* written (Dec 2026): 16 chapters (convex
  sets and functions, duality, algorithms with their rates and lower
  bounds, machine learning models and optimal transport), with exercises,
  solutions, data-driven figures and Essentials. Each chapter reviewed
  independently, then read again as a first-time reader; every box of
  the Essentials read against the book.
