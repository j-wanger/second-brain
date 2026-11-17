---
name: Failing only after repeats and auto-quarantine delayed real breaks
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
A large CI operator reports that its flake mitigations, failing a test only after 3 failures in a row and auto-quarantine, delay real breaks or mask real races.

## Sources
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: Google's 2016 flaky-tests post, followed from the blog; reported, not measured here

## History
- 2026-11-16 b64: created from Danjou's CI-for-agents post
