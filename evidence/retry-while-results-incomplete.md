---
name: Wait for the server's ready signal and retry while it marks results incomplete
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Before querying a language server, wait for its readiness event (such as rust-analyzer reporting quiescent); retry a completion query up to 30 times while the response is flagged incomplete, then drop keyword items and deduplicate.

## Sources
- sources/repos/microsoft__multilspy.md: src/multilspy/language_server.py and rust_analyzer.py (unmeasured)

## History
- 2026-11-18 b141: created from the multilspy repo study
