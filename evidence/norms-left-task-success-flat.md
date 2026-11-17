---
name: "Mined norms did not clearly raise task success"
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Given mined norms, one model solved 83 of 121 tasks against 72 without; joint success with all norms rose from 4 to 10, p 0.03125, not significant (0.375) after Holm correction over 12 comparisons.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: data/expected.json, exact McNemar; one run per task and condition

## History
- 2026-11-17 b104: created from the RepoNorm repo study
