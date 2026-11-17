---
name: Declare order-free nodes so both sides' additions merge
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Per language, mark the nodes whose children may be reordered, such as JSON object members; when both sides add children there, keep both and append the right side's additions. Treating order as free is a judgment a reviewer must see.

## Sources
- notes/items/codeberg-org-mergiraf-mergiraf.md: src/supported_langs.rs; the Markdown profile treats only link reference definitions as order-free, so table rows and prose still conflict

## History
- 2026-11-17 b84: created from mergiraf
