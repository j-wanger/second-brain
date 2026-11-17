---
name: Choose the significance test by what is known of the statistic
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
A known distribution of the statistic gets a parametric test. An unknown distribution with small data gets bootstrap or randomization; unknown with large data gets a sampling-free test (sign, McNemar, Wilcoxon).

## Sources
- notes/items/aclanthology-org-p18-1128.md: Section 3.3 and Figure 1, for one comparison of two systems on one test set; the paper itself says bootstrap is less effective for small test sets

## History
- 2026-11-17 b76: created from the Hitchhiker's Guide to significance testing
