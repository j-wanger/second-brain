---
name: A skill's effect flips sign between harnesses
aliases: [skill effects do not transfer]
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
With the same model, 40 of 98 skills flipped the sign of their effect between two coding-agent harnesses. Each arm ran once, so some flips may be run-to-run noise.

## Sources
- notes/items/arxiv-org-abs-2603-15401.md: SWE-Skills-Bench v2, Codex versus Claude Code harnesses; one run per arm

## History
- 2026-11-16 b30: created from the SWE-Skills-Bench paper
