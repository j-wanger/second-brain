---
name: Write the run record into the commit the run produced
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Wrap a command so its changes are saved as one commit whose message carries a machine-readable record of the command, inputs, outputs and exit code, so provenance has no separate log that can drift from history.

## Sources
- notes/items/docs-datalad-org-en-stable-generated-man-datalad-run-html.md: datalad run; run.py builds the record, rerun.py parses it back

## History
- 2026-11-16 b64: created from the datalad run manual and source
