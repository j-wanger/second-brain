---
name: "Population block: code-counted outcomes plus one short observation"
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Outcome counts across members are computed by a program, plus one short model observation. The prompt says read solved rollouts first, an attempt is not a fix, nothing to find is allowed, and do not restate counts.

## Sources
- notes/items/arxiv-org-abs-2610-36660.md: Sec. 3.1, group_distill.py; diagnosis falls back to the parent when fewer than 3 members have records
- sources/repos/YanShuo1992__PCE.md: the repo's distill prompt asks what solved rollouts did that failed ones did not, prints code-computed tallies and forbids restating them, and warns that an attempt is not a fix (unmeasured)

## History
- 2026-11-16 b19: created from PCE
- 2026-11-17 b108: Sources line from the PCE repo
