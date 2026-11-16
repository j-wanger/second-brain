---
name: "Population block: code-counted outcomes plus one short observation"
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Outcome counts across members are computed by a program, plus one short model observation. The prompt says read solved rollouts first, an attempt is not a fix, nothing to find is allowed, and do not restate counts.

## Sources
- notes/items/arxiv-org-abs-2610-36660.md: Sec. 3.1, group_distill.py; diagnosis falls back to the parent when fewer than 3 members have records

## History
- 2026-11-16 b19: created from PCE
