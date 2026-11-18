---
name: Feed partly generated code to a language server as an in-memory edit
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
To check code while a model generates it, insert the partial text into the language server's in-memory copy of the file, bump its version and send an incremental change notice; the new cursor position anchors the next completion query.

## Sources
- sources/repos/microsoft__multilspy.md: src/multilspy/language_server.py, used by monitor-guided decoding (unmeasured)

## History
- 2026-11-18 b141: created from the multilspy repo study
