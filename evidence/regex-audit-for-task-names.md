---
name: Audit proposed harness code for task names with a regex
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Ban benchmark task names in proposed harness code, and enforce it with a deterministic regex check over each proposal rather than trusting the instruction's wording.

## Sources
- notes/items/gh-stanford-iris-lab-meta-harness.md: the skill says never mention task names; the paper used regex audits; the note proposes the regex check as cheaper than trusting the wording
- sources/repos/THU-Agent__continual-harness-evolution.md: a trusted controller rejects candidate source containing a universal denylist (tests, verifier, solution, task.toml) or per-task forbidden strings before scoring; unmeasured

## History
- 2026-11-16 b32: created from the Meta-Harness repo
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-18 b157: Sources line from the Meta-Harness repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20900): Meta-Harness repo line removed: notes/items/gh-stanford-iris-lab-meta-harness.md (same repository) and the THU-Agent line citing the vendored controller already hold it; statement unchanged
