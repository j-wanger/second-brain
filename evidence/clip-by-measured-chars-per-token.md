---
name: Clip included files by their own characters-per-token ratio
kind: technique
attached_to:
  - {to: calibrate-token-estimates-on-gated-content, as: technique}
---
Cap extra context files at a token budget (20000 by default); on overflow, count the text's own tokens, derive its characters-per-token ratio, cut to 0.9 of the characters that ratio allows, and mark the text truncated.

## Sources
- sources/repos/qodo-ai__qodo-cover.md: settings/token_handling.py and configuration.toml; unmeasured

## History
- 2026-11-18 b150: created from the Qodo Cover repo study
