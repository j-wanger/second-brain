---
name: A checking sub-agent branches on how its reproduction test runs on base and patch
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
  - {to: abstain-when-unsupported, as: technique}
---
A sub-agent runs a minimal reproduction test on base and patched code: not failing on base, it asks for information; failing on base and passing on patch, it seeks missed risks; failing on both, it returns failure cases.

## Sources
- notes/items/arxiv-org-abs-2603-13258.md: MemCoder refining sub-agent, section 3.2; its checklist is advisory text

## History
- 2026-11-16 b50: created from MemCoder
- 2026-11-16 f-b50: also attached to abstain-when-unsupported (verifier b50, log 7532)
