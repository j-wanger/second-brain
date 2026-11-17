---
name: Cap the synthesis at three hypotheses citing known finding IDs
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Limit an audit's synthesis to at most three root-cause hypotheses, each citing only existing finding IDs and marked as inference to verify; a validator rejects unknown IDs or a fourth hypothesis.

## Sources
- sources/repos/Zhen-Bo__smell-check.md: scripts/validate_report.py and SKILL.md; unmeasured

## History
- 2026-11-17 b109: created from the smell-check repo study
