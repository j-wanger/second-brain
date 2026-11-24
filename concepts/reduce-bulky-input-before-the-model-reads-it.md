---
name: Reduce bulky input to what the task needs before the model reads it
aliases: [tool output reduction, log and page shrinking]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: model-history-changed-only-where-content-enters, type: overlaps, why: "shared: content is shrunk at the point it enters context; differs: this one says what to keep of a bulky input, that one forbids changing content after entry"}
---
Reduce bulky tool output or raw input, such as a log, data array, web page or image, to the parts the task needs before the model reads it, keeping errors and edges; a lossy reducer can cause confident errors.

## Implementations
- notes/items/gh-headroomlabs-ai-headroom.md: a compression layer cuts huge build logs and JSON search results before the model sees them, keeping the one fatal line (read, not run)
- sources/repos/headroomlabs-ai__headroom.md: a library and proxy compresses tool outputs, logs, JSON and files with type-specific compressors and keeps originals retrievable by hash

## History
- 2026-11-19 b169: created by the catch-all consolidation of keep-loaded-context-small (review/consolidate/keep-loaded-context-small.json): per-call reduction of bulky input is not what is loaded every turn (verifier b162), and no idea held it; admission rechecked
- 2026-11-19 f-b169: verifier b169 (log 22530): kept as its own idea (admission passes); resolved as partial: overlaps relation added to model-history-changed-only-where-content-enters on both files; statement unchanged
- 2026-11-23 b177: trimming-low-score-blocks-non-inferior and autocut-halved-window-lost-multi-session (mixed) attached from gbrain; statement unchanged
