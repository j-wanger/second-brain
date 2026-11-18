---
name: Fill the completion prompt from snippet sources by priority
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Fill an autocomplete prompt's token budget greedily from snippet sources in priority order (clipboard, recent files, visited and edited ranges, git diff, then import snippets), skipping snippets already in the cursor window and files already added.

## Sources
- sources/repos/continuedev__continue.md: core/autocomplete/templating/filtering.ts; a code comment says the diff is often too large, so lower-priority sources get no room; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
