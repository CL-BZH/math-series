# Roadmap of the series

One repository per topic, for the upper undergraduate and lower graduate
level. Each book cites the others by number instead of proving their
results again. All the books are complete and may still be revised.

## The books, in reading order

| # | Book | Repository | Builds on |
|---|------|------------|-----------|
| 1 | Real Analysis | [real-analysis](https://github.com/CL-BZH/real-analysis) | school algebra and sets |
| 2 | Linear and Multilinear Algebra | [linear-algebra](https://github.com/CL-BZH/linear-algebra) | Real Analysis |
| 3 | Topology | [topology](https://github.com/CL-BZH/topology) | Real Analysis |
| 4 | Advanced Calculus for Machine Learning | [advanced-calculus-for-ml](https://github.com/CL-BZH/advanced-calculus-for-ml) | Real Analysis, Linear Algebra |
| 5 | Measure Theory | [measure-theory](https://github.com/CL-BZH/measure-theory) | Real Analysis |
| 6 | Complex Analysis | [complex-analysis](https://github.com/CL-BZH/complex-analysis) | Topology, Measure Theory |
| 7 | Functional Analysis | [functional-analysis](https://github.com/CL-BZH/functional-analysis) | Topology, Measure Theory |
| 8 | Distribution Theory | [distribution-theory](https://github.com/CL-BZH/distribution-theory) | Measure Theory |
| 9 | Differential Geometry | [differential-geometry](https://github.com/CL-BZH/differential-geometry) | Topology, Linear Algebra (analysis in R^n from Advanced Calculus and Measure Theory) |
| 10 | Probability for Machine Learning | [probability](https://github.com/CL-BZH/probability) | Measure Theory (Ch. 13–17), Linear Algebra, Advanced Calculus, Functional Analysis (kernels) |
| 11 | Convex Optimization | [convex-optimization](https://github.com/CL-BZH/convex-optimization) | Linear Algebra, Topology, Advanced Calculus (projection, gradient descent, KKT), Measure Theory (conditional expectation, one chapter), Functional Analysis (kernels) |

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
