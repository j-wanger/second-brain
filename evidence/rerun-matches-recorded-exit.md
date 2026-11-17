---
name: Count a rerun as reproduced when its exit code matches the record
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Replay a recorded run and count it reproduced when the new exit code equals the recorded one, so a same-way failure also reproduces; append the original commit to a chain of reruns.

## Sources
- notes/items/docs-datalad-org-en-stable-generated-man-datalad-run-html.md: datalad rerun

## History
- 2026-11-16 b64: created from the datalad run manual and source
