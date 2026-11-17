---
name: High reasoning effort used up a fixed episode budget
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
At high reasoning effort, reasoning took about 40% of each action call's tokens and smoke episodes ran out of their 100,000-token budget before finishing, so the default became no reasoning, recorded in the launch manifest.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: profiles/README.md; smoke runs only, one runtime model, no sample size stated

## History
- 2026-11-17 b108: created from the AgentSWE repo
