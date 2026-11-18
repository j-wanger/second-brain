---
name: Fill a lost tool result with a synthetic error
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Track pending tool-call IDs; when a new message arrives before every result is in, fill each missing result with a synthetic error saying the result was lost, so the transcript never holds an unpaired tool call.

## Sources
- sources/repos/opendev-to__opendev.md: validated_list.rs and CONTEXT_ENGINEERING.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
