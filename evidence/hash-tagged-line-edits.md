---
name: Address edits by line under a content-hash tag that refuses stale reads
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Show a read file under a header carrying a hash of its content and let edits address its lines by number; an edit whose tag no longer matches the file changes nothing, since the file changed since it was read.

## Sources
- sources/repos/skeeto__prospero.md: src/edit.cpp hashline format; the benchmark in edit-formats-saturated-one-line-fixes measured its re-reads and failed edits

## History
- 2026-11-18 b156: created from the Prospero repo study
