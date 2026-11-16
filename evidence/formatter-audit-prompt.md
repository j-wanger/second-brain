---
name: Audit every formatter against what its code did
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
A coding agent lists every formatter, compares what each prints with what the code did, cites file, line and quoted output, and fixes nothing.

## Sources
- notes/items/arxiv-org-abs-2610-32110.md: docs/audit-prompt.md; one audit run shown, which found an approved mutation reported as guaranteed

## History
- 2026-11-16 b19: created from the formatter-overclaim paper
