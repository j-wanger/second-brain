---
name: Continue a reply cut at the output limit by prefill
kind: technique
attached_to:
  - {to: generation-unit-size-matters, as: technique}
---
When the model stops at its output-token limit and supports assistant prefill, send the partial reply back as an assistant prefix and keep generating instead of failing.

## Sources
- sources/repos/Aider-AI__aider.md: base_coder.py; without prefill support the run is marked exhausted

## History
- 2026-11-17 b87: created from the aider repo note
