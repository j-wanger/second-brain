---
repo: gostevehoward__confseq
url: https://github.com/gostevehoward/confseq
commit: 5ffe733ca2447a2e28c2c91f3b00086173f2ab2c
studied: 2026-11-16
files_read: [README.md, src/confseq/README.md, src/confseq/betting.py]
---
A C++/Python/R statistics library for confidence sequences, uniform boundaries and always-valid p-values, used for sequential A/B testing and best-arm identification.

## Items

### 1. technique: Betting-based confidence sequences give time-uniform bounds on the mean of observations bounded between 0 and 1 (e.g. pass/fail scores), for sequential A/B comparisons
file: `README.md`
> This library supports calculation of uniform boundaries, confidence sequences,
> and always-valid p-values. These constructs are useful in sequential A/B
> testing, best-arm identification, and other sequential statistical
> procedures.
file: `src/confseq/betting.py`
>     Betting-based confidence sequence
> 
>     Parameters
>     ----------
>     x, array-like
>         The vector of observations between 0 and 1.
