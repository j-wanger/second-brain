---
name: Split a tool call's time into phases and union overlaps
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When analysing session latency, split each tool call's lifecycle into dispatch wait, approval wait, hooks and actual execution, and sum the union of overlapping intervals, so concurrent tools and subagents are not counted twice.

## Sources
- sources/repos/QoderAI__better-harness.md: session performance spec and the evidence host's intervals.rs; a long Bash lifecycle must never be labelled as command execution; unmeasured

## History
- 2026-11-17 b103: created from the better-harness repo study
