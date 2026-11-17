---
name: Repeat the format rules at the prompt's end when they fit
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Repeat a reminder of the output-format rules at the end of the prompt, as a system message or appended to the last user message, only when the total still fits under the model's input limit.

## Sources
- sources/repos/Aider-AI__aider.md: base_coder.py; the position is set per model; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
