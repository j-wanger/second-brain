---
name: A keyword score of review-comment severity matched the wrong words
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
A review-comment signal score counted a comment as severe when any keyword appeared as a lowercase substring, so "rce" matched "source" and "force" and "oom" matched "room"; it measured mention of a severe topic, not correctness.

## Sources
- notes/items/arxiv-org-abs-2604-03196.md: the paper's figshare notebook (keyword in body_lower), read by the note; two raters hand-coded results afterwards (kappa 0.75), which reduces but does not remove false hits; released data disagree with the paper's counts

## History
- 2026-11-17 b83: created from the MSR '26 code review agents study
