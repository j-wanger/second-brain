---
name: A model cascade's failure detector read the wrong message and was tested only on a mock
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Read in code, goose's removed cascade scanned the assistant's reply for tool errors, though tool responses arrive in the next user-role message, and matched substrings like "actually, " in the model's own text; its test used only a mock error.

## Sources
- notes/items/gh-aaif-goose-goose.md: deleted lead_worker.rs read at the merge parent; inferred from the code, not run

## History
- 2026-11-17 b75: created from goose
