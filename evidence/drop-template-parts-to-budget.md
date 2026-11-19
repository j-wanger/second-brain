---
name: Drop template parts in a fixed order until the prompt fits its budget
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Render the prompt template; while it is over its token budget, blank the last template variable in order of appearance and render again, so the trimming order is fixed by where each part sits.

## Sources
- notes/items/gh-zju-aces-ise-chatunitest.md: ChatUniTest PromptTemplate.java; a deterministic budget, not a learned choice

## History
- 2026-11-17 f-b73: created (verifier b73, log 11282): moved out of fit-start-injection-to-host-cap, whose statement is about a host's silent cap on start injections
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): blanks template parts to fit one prompt budget
