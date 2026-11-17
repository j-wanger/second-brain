---
name: Fit the start injection under the host's silent cap by dropping whole items
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
When the host silently cuts injected text past a cap (10,000 characters for hook output), render the block, measure it, and drop whole items in fixed priority order until it fits.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: ContextBudget.ts drops full narratives, then the last-session summary, the last reply, old sessions, then old observations
- notes/items/gh-zju-aces-ise-chatunitest.md: render the prompt template and, while over maxPromptTokens, blank the last template variable in order of appearance and render again

## History
- 2026-11-16 b61: created from claude-mem
- 2026-11-17 b73: Sources line from the ChatUniTest repo study
