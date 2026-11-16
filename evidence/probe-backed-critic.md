---
name: The critic may say done only after its own probe
aliases: [claim-guided review, checklist with evidence]
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The critic gets the task and the diff, not the agent's trajectory, runs its own probes without editing, and returns a checklist of requirement, met, evidence. It may mark done only when a probe it ran shows the requirement holds.

## Sources
- notes/items/arxiv-org-abs-2610-34577.md: Rethinking Verification in Agent Harnesses, Appendix E.4; adding the trajectory cost 29-43% more and helped on one of three benchmarks

## History
- 2026-11-16 b4: created from Rethinking Verification in Agent Harnesses
