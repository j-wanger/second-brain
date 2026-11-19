---
name: Index large tool output and return only titles and previews
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
When tool output exceeds a threshold (5 KB) and the call states an intent, index the full output into a local full-text store and return only section titles, first-line previews and searchable terms; smaller output passes unchanged.

## Sources
- notes/items/gh-mksglu-context-mode.md: src/server.ts; the agent must write an intent and then search, which adds turns

## History
- 2026-11-16 b53: created from context-mode
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-call tool output indexed and previewed
- 2026-11-19 f-b169: verifier b169 (log 22792): moved from tool-interface-is-context to reduce-bulky-input-before-the-model-reads-it (technique): a harness-wide reducer of any bulky tool output, not one tool's interface
