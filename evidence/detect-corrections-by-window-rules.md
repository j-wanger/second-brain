---
name: Detect user corrections by window rules, linked to the message
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Find user corrections in transcripts without a model: an assistant-user-assistant window whose user text is at most 200 bytes, at least 15 trimmed, and has corrective wording. Link each finding to its message and check the session before acting.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/friction/detect_corrections.go and docs/quality.md (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
