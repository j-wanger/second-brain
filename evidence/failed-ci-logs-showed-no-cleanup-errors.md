---
name: Reading failed CI logs refuted an assumed flake class
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
A claim held that most flakes were temp-folder cleanup errors. The first-attempt logs of 16 failed or re-run CI runs showed none: 15 named a failing test, and the runner's folder-not-removed line appeared zero times.

## Sources
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: one project, 16 main runs over two days

## History
- 2026-11-17 b78: created from the Node fs.rm docs study
