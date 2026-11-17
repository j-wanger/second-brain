---
name: A gate writes one audit line per call, including passthrough
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A tool-call gate appends one JSONL line per call, passthrough included: decision, deciding rule, every match, the raw payload cut at 1024 characters with its original length, and any error. A failed log write never changes the decision.

## Sources
- notes/items/gh-kornysietsma-tool-gate-hook.md: tool-gate-hook's auditing module (read in code; unmeasured)

## History
- 2026-11-16 b46: created from tool-gate-hook
