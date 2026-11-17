---
name: Count memory as acted on only when its specific content is executed
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Count a memory entry as acted on only when memory-specific content, such as a named file, function or flag, appears in a later executed action; generic advice like 'run the tests' does not count.

## Sources
- notes/items/arxiv-org-abs-2611-01718.md: Sec 3.4; the note proposes the identifier check as a deterministic proxy, untested
- notes/items/gh-homy-xu-memtrace.md: MemTrace accepts a claimed memory use only if it names an entity in a delivered block and a later action touched that entity, else logs a rejection reason

## History
- 2026-11-16 b30: created from MemUse
- 2026-11-16 b53: Sources line from MemTrace
