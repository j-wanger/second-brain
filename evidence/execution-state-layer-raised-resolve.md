---
name: An execution-state layer raised resolve rate and cut cost
kind: finding
attached_to:
  - {to: propagate-invalidation, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
On 500 SWE-bench Verified tasks, a code-only state layer around an unmodified agent raised two models from 56.2% to 64.2% (59 recovered, 19 regressed) and 75.8% to 81.0%, cutting cost 28.9% and 31.8%.

## Sources
- notes/items/arxiv-org-abs-2608-00808.md: Tables 1 to 4, mini-swe-agent; one run per task, Python only, no public code; with Codex re-reads fell only 6.1%, so that gain is unexplained

## History
- 2026-11-16 b54: created from Ledger
