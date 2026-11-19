---
name: Splitting large files cut whole-file reads, not windowed lookups
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: mixed}
---
In an offline simulation, splitting large source files cut the naive cost of reading a definition's whole file about 3x but barely moved a grep plus 200-line window lookup; stripping comments raised per-window tokens.

## Sources
- sources/repos/NousResearch__hermes-agent.md: evals/codebase_navigability; simulated lookup policy, no model calls

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
- 2026-11-17 f-b100: also attached as evidence- to code-structure-sets-agent-cost (verifier b100, log 14468): splitting files barely moved the windowed lookup cost
- 2026-11-18 x: attached both for and against passing-code-still-erodes; now one mixed attachment (owner ruling: mixed type)
