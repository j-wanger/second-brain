---
name: Unit tests passed a tool change that broke search
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
An AI-chosen rewrite of a review agent's tool-call logic passed unit tests and a few examples but broke a global-search tool that users hit on first try; afterwards core-path changes had to pass the full 200-PR eval set.

## Sources
- sources/repos/alibaba__open-code-review.md: retrospective blog post; one incident, no rate; one eval run takes 8 hours

## History
- 2026-11-17 b112: created from the open-code-review repo study
