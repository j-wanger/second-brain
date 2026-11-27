---
name: "Label environment-caused failures and keep them visible in comparisons"
kind: technique
attached_to:
  - {to: separate-environment-faults, as: technique}
---
Label each failed run for whether the environment was at fault, keeping the failure visible. In a paired comparison, disclose any exclusion or analyse it separately, and still count faults the product must handle.

## Sources
- notes/items/gh-meridianlabs-ai-inspect-scout.md: proposed by the note (grep for ENOSPC, docker, a missing task path); not run
- notes/items/gh-vercel-labs-durable-harness.md: published numbers run with crash drills off, and rounds touched by cold starts, stalls or recoveries are flagged and excluded

## History
- 2026-11-16 b22: created from Inspect Scout
- 2026-11-17 b69: attached vercel-labs/durable-harness
- 2026-11-19 b169: moved from verbal-reflection-on-failure to separate-environment-faults (consolidation): member of the new idea separate-environment-faults
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
