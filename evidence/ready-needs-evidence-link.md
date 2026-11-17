---
name: A lane cannot claim ready without an evidence link
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A worker cannot be marked ready without at least one evidence link and final text, and cannot be closed unless it is ready; both are stored on its record.

## Sources
- notes/items/gh-sisyphuslabs-dori-superagent.md: ready() and done() in src/harness.ts; unmeasured

## History
- 2026-11-16 b47: created from the dori-superagent study
