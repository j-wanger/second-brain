---
name: Write no run record when nothing changed or the command failed
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
A run that changed nothing writes no record, a failing command saves nothing by default, and a report mode lists what a rerun would do without running it.

## Sources
- notes/items/docs-datalad-org-en-stable-generated-man-datalad-run-html.md: datalad run and rerun --report

## History
- 2026-11-16 b64: created from the datalad run manual and source
