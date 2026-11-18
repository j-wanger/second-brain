---
name: Hide code bodies behind placeholders that raise an error
aliases: [blind test writing, implementation hidden]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
To have an agent write tests without seeing the code under test, show only interface declarations and replace hidden bodies with placeholders that raise an "implementation hidden" error, so it can run code but gets no behavioral feedback.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench target-hidden and all-hidden views
- sources/repos/code-philia__Req2Test-Bench.md: docs/views.md target-hidden view, including the helpers the target methods delegate to

## History
- 2026-11-16 b9: created from Req2Test-Bench
- 2026-11-17 b119: Sources line from the Req2Test-Bench repo; statement unchanged
