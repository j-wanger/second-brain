---
name: Single-trial reads of a prompt change reversed with more trials
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Two single-trial reads of a prompt change gave confidently wrong conclusions in succession; both reversed at three trials and resolved only at four to seven, because the baseline sampled a tri-modal distribution.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: one calibration episode; the authors set N=3 as the floor and run more trials before more fixtures when three disagree

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
