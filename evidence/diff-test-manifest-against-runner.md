---
name: Check a test writer's manifest against the runner's test names
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Require the test writer to list the tests it added in a manifest, and check the manifest by diffing it against the test names the runner actually reports, instead of with a model judge.

## Sources
- notes/items/arxiv-org-abs-2605-08366.md: the note's proposal; SWE Atlas itself checks manifest honesty with an LLM judge (unmeasured)

## History
- 2026-11-16 b56: created from SWE Atlas
