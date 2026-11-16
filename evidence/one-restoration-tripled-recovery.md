---
name: Resuming once with patch and history kept tripled recovery
status: dropped
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
---
After an agent escalated, one scripted restoration of the blocker that kept the patch and history and resumed on the remaining budget raised solved-after-restoration from 7.6% to 21.8%.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: ImpasseBench Section 4, one model

## History
- 2026-11-16 b13: created from ImpasseBench
- 2026-11-16 f-b13: dropped (verifier b13: spend-before-the-run claims continuing beats a cold restart, but the source has no cold-restart arm and does not say what 7.6% is compared with); no idea in the store fits the cross-arm comparison
