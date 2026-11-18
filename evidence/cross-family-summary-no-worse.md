---
name: A summary from another model family served the debugger as well
kind: finding
attached_to:
  - {to: helper-family-need-not-match, as: evidence+}
---
A small model's log summary fed to a Haiku debugger scored 0.654 against 0.583 for Haiku's own; for a Sonnet debugger a gpt-5-mini summary scored 0.686 against 0.704 for a Haiku summary. Cross-family summaries won on 3 of 4 diagnosers.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report; gpt-5-mini map-reduce summarizer against a Haiku summarizer; 35 cases, two summarizers; the claim is scoped to this task

## History
- 2026-11-17 b124: created from the LogDx repo study
- 2026-11-17 f-b124: statement states the Sonnet row (verifier b124, log 17298): a smaller helper's summary cost the larger main model only 0.018, which is what bears on helper size
- 2026-11-17 f-fix-b127: Sonnet row corrected (verifier fix-b127, log 18044): 0.704 is a Haiku summary, not Sonnet's own; with no helper set against the main model doing the job, detached from small-model-for-narrow-helpers and attached to the new idea helper-family-need-not-match
