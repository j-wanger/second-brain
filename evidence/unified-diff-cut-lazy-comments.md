---
name: Unified diffs cut lazy comments on a refactoring benchmark
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On 89 refactoring tasks, gpt-4-1106-preview scored 20% writing SEARCH/REPLACE blocks, with lazy comments on 12 tasks, and 61% writing unified diffs, with 4; gpt-4-0613 went from 26% to 59%.

## Sources
- sources/repos/Aider-AI__aider.md: 2023-12-21-unified-diffs post; the per-task check is not a rigorous test of the refactor; 28% of tasks exceed gpt-4-0613's 8k context, capping it at 72%; trial count not stated
- conflicts with: search-replace-beat-unified-diff

## History
- 2026-11-17 b87: created from the aider repo note
