---
name: Edit a harness by contrasting runs of one task under candidates
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
With no answer key, run the same task under the base harness and candidate edits, and let a composer edit the harness from the behavioural contrast between those runs; the contrast is not a correctness check.

## Sources
- notes/items/arxiv-org-abs-2610-14224.md: Propose-Probe-Compose, Section 2.2; Section 2.2.1 says it is not a correctness check
- notes/items/gh-google-research-harness2.md: repo: base rollouts then 2k proposer sessions, each candidate rolled out once

## History
- 2026-11-16 b30: created from Harness^2
- 2026-11-16 b31: Sources line from the Harness2 repo; statement unchanged
