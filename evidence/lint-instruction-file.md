---
name: Lint an agent instruction file with code
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Lint an agent instruction file deterministically: required sections, a test command present, leftover placeholders, secret patterns, and inline-code paths that must exist under the repo root.

## Sources
- notes/items/gh-antoga-agents-contract.md: scripts/agents_lint.py, stdlib only, exit codes 0/1/2 and a strict mode (unmeasured)
- sources/repos/AntoGA__agents-contract.md: scripts/agents_lint.py also warns above 32 KiB, since Codex reads at most 32 KiB of project instructions by default

## History
- 2026-11-17 b73: created from the agents-contract repo study
- 2026-11-17 b88: Sources line from the repo itself; statement unchanged
