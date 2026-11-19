---
name: "Deny noisy build commands whose output is not redirected"
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
A pre-tool hook parses shell commands with a quote-aware token walk, denying workspace build, test and lint runs whose output is not bounded by a redirect or pager, telling the agent to write a log and read its tail.

## Sources
- sources/repos/fallow-rs__fallow.md: .claude/hooks/pre-bash-guard.py; contrast block-filtering-of-check-output, which refuses piping check output into tail (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
