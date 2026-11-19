---
name: Allow rules exclude chained shell commands instead of parsing them
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
  - {to: permission-rules-match-the-harm, as: technique}
---
Do not parse shell commands in a permission gate; give every allow rule an exclusion pattern for chaining operators and anchor it at the start, so a chained command misses the allow and falls through to a human prompt.

## Sources
- sources/repos/kornysietsma__tool-gate-hook.md: examples/claude.toml and the configuration guide: an over-broad allow is the dangerous mistake (unmeasured)

## History
- 2026-11-18 b136: created from the tool-gate-hook repo study
- 2026-11-19 b168: attached to permission-rules-match-the-harm as technique (promotion pass): a prefix allow rule over shell text matches a chained command
