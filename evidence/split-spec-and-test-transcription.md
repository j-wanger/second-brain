---
name: Split what the spec writer and the test reader each see
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
To check tests against a task description, one agent writes a spec from the description and a source copy with the selected tests removed; separate agents transcribe the tests and connect them to the spec without ever seeing the description.

## Sources
- notes/items/arxiv-org-abs-2610-09159.md: SpecGuard agents.py and workspace.py; the connecting agent caused 69% of wrong verdicts
- sources/repos/prmbiy__specguard.md: agents.py omits the natural-language task from the test agent; the spec agent's shell gets a constructed filesystem without tests, network or credentials

## History
- 2026-11-17 b75: created from SpecGuard
- 2026-11-18 b149: Sources line from the SpecGuard repo study
