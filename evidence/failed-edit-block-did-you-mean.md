---
name: A failed edit block returns the nearest real lines
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When an edit block fails to match, name each failed block, show the most similar actual lines, flag edits already present, and tell the model to resend only the failed blocks.

## Sources
- sources/repos/Aider-AI__aider.md: editblock_coder.py; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
