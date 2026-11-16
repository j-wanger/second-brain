---
name: The test-data sample was the largest noise source
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Randomizing one source at a time, 200 runs each on five tasks, data sampling gave the most variance; weight init was usually under half of it, on par with data order, and hyperparameter search added about as much as init.

## Sources
- notes/items/arxiv-org-abs-2103-03098.md: Bouthillier et al., Sec. 2.2 and Figure 1; five deep-learning tasks, about 8 GPU years

## History
- 2026-11-16 b25: created from Accounting for Variance in ML Benchmarks
