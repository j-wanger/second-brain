---
name: A script decides whether the agent has work before it runs
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A pre-agent script decides if there is work: a design record only above 100 core-line additions or with a label, the diff withheld above 300 files; otherwise the agent calls noop with the measured count; the drafter may return insufficient_evidence.

## Sources
- sources/repos/githubnext__gh-cao.md: .github/workflows/design-decision-gate.md; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
