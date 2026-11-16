---
name: Rerun failed parts only, refusing when the change may be the cause
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Rerun only the failed parts of a change's CI, and refuse when the change's head no longer matches the approved commit or when any failure log names a file the change touched.

## Sources
- notes/items/gh-nodejs-reliability.md: node-core-utils resume_ci.js with failure_file_scanner.js, which maps test/x.js to x

## History
- 2026-11-16 b22: created from Node.js reliability reports
