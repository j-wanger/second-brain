---
name: Refuse to grow an instruction file past what the agent reads
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep one shared rules block in a single instruction file that other agents' files import, and refuse a sync that would grow it past 32 KiB, the amount one agent reads of project docs by default.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/rules.py (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
