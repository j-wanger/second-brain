---
name: A gate writes one audit line per call, including passthrough
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A tool-call gate appends one JSONL line per call, passthrough included: decision, deciding rule, every match, the raw payload cut at 1024 characters with its original length, and any error. A failed log write never changes the decision.

## Sources
- notes/items/gh-kornysietsma-tool-gate-hook.md: tool-gate-hook's auditing module (read in code; unmeasured)
- sources/repos/Agile-V__agentic_agile_v.md: Agile-V's hooks append guardrail decisions as JSONL; write failures go to stderr and never block enforcement

## History
- 2026-11-16 b46: created from tool-gate-hook
- 2026-11-17 b86: Sources line from the Agile-V repo note
- 2026-11-18 b136: Sources line added from the tool-gate-hook repo study
- 2026-11-18 f-b136: kornysietsma__tool-gate-hook line removed (verifier b136, log 18688): the b46 note line already cites the auditing module
