---
name: Excerpt large tool output by format, saving the full text
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
For large tool output, a judge names the producing tool and a per-format parser keeps the exact failing and diagnostic lines, nothing paraphrased; the full output goes to a file named in the excerpt. Only the newest result changes.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/excerpt.ts; changing only the newest entry keeps the prompt cache prefix

## History
- 2026-11-17 b91: created from the pi-warden repository
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-call tool output excerpted for the agent
- 2026-11-19 f-b169: verifier b169 (log 22799): moved from tool-interface-is-context to reduce-bulky-input-before-the-model-reads-it (technique): a per-format reducer keeping errors, beside condense-command-output
