# Roadmap of the series

One repository per topic, for the upper undergraduate and lower graduate
level. Each book cites the others by number instead of proving their
results again. Each book's README marks the status of every chapter:
*drafted* (written, not yet checked by the author) or *reviewed* (checked
by the author).

## The books, in reading order

| # | Book | Repository | Builds on | Book | Essentials |
|---|------|------------|-----------|------|------------|
| 1 | Real Analysis | [real-analysis](https://github.com/CL-BZH/real-analysis) | school algebra and sets | in progress | drafted |
| 2 | Linear and Multilinear Algebra | [linear-algebra](https://github.com/CL-BZH/linear-algebra) | Real Analysis | in progress | drafted |
| 3 | Topology | [topology](https://github.com/CL-BZH/topology) | Real Analysis | drafted | drafted |
| 4 | Advanced Calculus for Machine Learning | [advanced-calculus-for-ml](https://github.com/CL-BZH/advanced-calculus-for-ml) | Real Analysis, Linear Algebra | in progress | drafted |
| 5 | Measure Theory | [measure-theory](https://github.com/CL-BZH/measure-theory) | Real Analysis | drafted | drafted |
| 6 | Complex Analysis | [complex-analysis](https://github.com/CL-BZH/complex-analysis) | Topology, Measure Theory | drafted | drafted |
| 7 | Functional Analysis | [functional-analysis](https://github.com/CL-BZH/functional-analysis) | Topology, Measure Theory | drafted, independently checked | drafted |
| 8 | Distribution Theory | [distribution-theory](https://github.com/CL-BZH/distribution-theory) | Measure Theory | drafted | drafted |
| 9 | Differential Geometry | [differential-geometry](https://github.com/CL-BZH/differential-geometry) | Topology, Linear Algebra (analysis in R^n from Advanced Calculus and Measure Theory) | drafted | drafted |
| 10 | Probability for Machine Learning | [probability](https://github.com/CL-BZH/probability) | Measure Theory (Ch. 13–17), Linear Algebra, Advanced Calculus, Functional Analysis (kernels) | drafted | drafted |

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
```

Dashed arrows: only a few results are used (for Differential Geometry,
analysis results quoted in an appendix; for Probability, reproducing
kernels in the Gaussian process chapter).

## Next

- Essentials: all nine books have drafted and calibrated Essentials
  (Advanced Calculus last, replacing its cheat sheets).
- Essentials: consistency pass done (Dec 2026): every box states its
  setting, a method box in every chapter where the book has a procedure,
  proof boxes in all nine volumes.
- Books: probability is the next book (scope approved Dec 2026), working
  title *Probability for Machine Learning*, starting where Measure Theory
  Ch. 13--17 stop. Five parts, about 18 chapters: Gaussian structure
  (Gaussian vectors, Gaussian processes); concentration (Chernoff,
  Hoeffding, Bernstein, martingale bounds, high dimension, generalisation
  bounds); information (entropy, KL, mutual information, maximum entropy,
  variational inference); Markov chains and Monte Carlo (ergodic theorem,
  mixing, importance sampling, MCMC, Langevin); continuous time (Brownian
  motion, Ito calculus, SDEs and Fokker--Planck, Kalman and particle
  filters, diffusion models). Repository CL-BZH/probability set up from
  the series layout (Dec 2026); all 18 chapters drafted, with exercises,
  solutions and data-driven figures; reviewed (six independent
  reviewers), and its Essentials drafted and calibrated (Dec 2026). The
  all-in-one volume shows a placeholder until the Essentials are
  published by the book's workflow.
