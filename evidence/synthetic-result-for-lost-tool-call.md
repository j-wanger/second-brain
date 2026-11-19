---
name: Fill a lost tool result with a synthetic error
kind: technique
attached_to:
  - {to: model-history-changed-only-where-content-enters, as: technique}
---
Track pending tool-call IDs; when a new message arrives before every result is in, fill each missing result with a synthetic error saying the result was lost, so the transcript never holds an unpaired tool call.

## Sources
- sources/repos/opendev-to__opendev.md: validated_list.rs and CONTEXT_ENGINEERING.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
