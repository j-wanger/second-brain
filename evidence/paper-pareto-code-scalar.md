---
name: "A paper's Pareto frontier was a scalar top-3 in its code"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A self-improvement paper describes selecting from a Pareto frontier, but its code ranks candidates on one scalar into a top-3 frontier; the reported method and the run code differed.

## Sources
- notes/items/gh-sentient-agi-evoskill.md: EvoSkill src/registry/manager.py update_frontier; code reading only

## History
- 2026-11-16 b28: created, from the EvoSkill repo
