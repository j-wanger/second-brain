---
name: A summary from another model family served the debugger as well
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
A small model's log summary fed to a Haiku debugger scored 0.654 against 0.583 for Haiku's own; for a Sonnet debugger it cost only 0.018 against Sonnet's own. Cross-family summaries won on 3 of 4 diagnosers.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report; gpt-5-mini map-reduce summarizer; Sonnet lost 0.018 with it; 35 cases, two summarizers; the claim is scoped to this task

## History
- 2026-11-17 b124: created from the LogDx repo study
- 2026-11-17 f-b124: statement states the Sonnet row (verifier b124, log 17298): a smaller helper's summary cost the larger main model only 0.018, which is what bears on helper size
