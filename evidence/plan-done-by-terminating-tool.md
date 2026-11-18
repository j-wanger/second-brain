---
name: Planning ends by a terminating tool call carrying the whole plan
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
End planning with a standalone terminating tool call carrying the full plan, up to 50,000 characters and rejected rather than truncated; never infer completion from prose, and make each revision a complete replacement, not a delta.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-plan-mode completion-tool.ts, README and prompt.ts; unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
