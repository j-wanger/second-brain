---
name: Review caught one selection skip; the shipped two needed boundary cases
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
In one CI selection change, a human reviewer caught one skip by reading; the two bugs that shipped appeared only on boundary cases (a push to main, a skipped aggregate check).

## Sources
- notes/items/gh-zed-industries-zed-pull-26551.md: single pull request

## History
- 2026-11-16 b64: created from the Zed CI refactor pull request study
