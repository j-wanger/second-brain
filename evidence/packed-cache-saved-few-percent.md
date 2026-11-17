---
name: Packing the compile cache saved 2-3% of a real workflow
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
On a real workflow, packing the compile cache into one file saved 20–24 ms per cache-enabled process, 2–3% overall: a clear per-process gain moved the whole run little.

## Sources
- notes/items/gh-nodejs-node-issues-66584.md: reported in an issue comment; one workflow

## History
- 2026-11-17 b78: created from Node issue 66584
