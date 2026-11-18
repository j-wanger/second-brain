---
name: Generic fan-out by location matched one-agent-per-bug-class at 40% of the cost
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
An undirected fan-out of generic review agents over contiguous line ranges matched a pipeline with one agent per bug class on recall at ~40% of its cost, twice, on both corpora. The two splits still find different bugs.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/AGENTS.md; internal harness, sealed corpora; models and per-cell numbers not quoted; both axes now run

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
