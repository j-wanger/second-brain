---
name: Reject an automated edit that adds parse errors
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Count syntax-tree error nodes in a file before and after each automated edit, and refuse the edit when the count rose.

## Sources
- notes/items/gh-uber-piranha.md: apply_edit in Piranha panics on a rise, so one bad edit kills the run unless the caller catches it per file, as the Spark plugin does
- notes/items/arxiv-org-abs-2405-15793.md: an edit adding a new flake8 syntax error is reverted, and the agent sees the error, its edit and the original; pre-existing errors are ignored

## History
- 2026-11-16 b39: created from the Piranha study
- 2026-11-16 b49: Sources line from SWE-agent; statement unchanged
