---
name: Enable strict schema per provider and downgrade once on rejection
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Enable schema-constrained output per provider from a conservative allowlist; when a provider rejects it, cache that provider and model as unsupported and retry once in plain JSON mode with the schema written into the prompt.

## Sources
- sources/repos/kodustech__kodus-ai.md: libs/llm/byok-to-vercel.ts and README; a wrong off costs a slow first call, a wrong on regresses silently

## History
- 2026-11-18 b136: created from the kodus-ai repo study
