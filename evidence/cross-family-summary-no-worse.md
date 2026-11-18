---
name: A summary from another model family served the debugger as well
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
A small model's log summary fed to a Haiku debugger scored 0.654 against 0.583 for Haiku summarizing for itself; across 4 diagnosers a cross-family summary won 3 times, so same-family pairing gave no advantage.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report; gpt-5-mini map-reduce summarizer; Sonnet lost 0.018 with it; 35 cases, two summarizers; the claim is scoped to this task

## History
- 2026-11-17 b124: created from the LogDx repo study
