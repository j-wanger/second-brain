---
status: dropped
dropped_why: "verifier b87, log 13130: the technique keeps older copies in view and labels the newest as true, the both-in-view case drop-stale-before-exposure says is unreliable; held there as the case to avoid"
name: Mark the latest file contents as the true copy
kind: technique
attached_to:
  - {to: drop-stale-before-exposure, as: technique}
---
Label the message carrying current file contents as the true contents, overriding older copies in history, and label the repo summary read-only, so stale or summarized code is not edited.

## Sources
- sources/repos/Aider-AI__aider.md: base_prompts.py; older copies stay in context; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
- 2026-11-17 f-b87: dropped (verifier b87, log 13130): held instead as an Implementations line on drop-stale-before-exposure marked the case to avoid, one outcome per item
