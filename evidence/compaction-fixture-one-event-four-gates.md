---
name: One compaction event showed up as four downstream gate failures
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence+}
---
In a deterministic fixture, removing four named context records at one compaction boundary failed four of six layer gates (retrieval, recovery, grading, review), and every failed gate event pointed back to that one compaction event.

## Sources
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: companion/coupling/FINDINGS.md; a harness result built to show the signature, invoking no model; says nothing about how often a production compactor causes this

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study
