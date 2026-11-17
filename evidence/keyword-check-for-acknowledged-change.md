---
name: Detect an acknowledged update or conflict with keyword rules
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score whether an answer acknowledges a memory update or a conflict with keyword rules, a change marker with from and to or previously and now, or words such as conflict, contradict, uncertain, rather than a model judge.

## Sources
- sources/repos/TaoZhen1110__MemConflict.md: eval_scoring.py; unmeasured, and no check of the rules against labels

## History
- 2026-11-17 b106: created from the MemConflict repo
