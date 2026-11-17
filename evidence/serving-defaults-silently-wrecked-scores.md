---
name: Serving defaults silently wrecked a model's benchmark score
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
A local server's default 2k context window silently dropped older messages and pulled an otherwise excellent fp16 model to GPT-3.5 Turbo level; one buggy provider scored 0.5% with a highly capable model.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-11-21 quantization post; single runs (+/- 1-2%); the article was revised several times after community feedback

## History
- 2026-11-17 b87: created from the aider repo note
