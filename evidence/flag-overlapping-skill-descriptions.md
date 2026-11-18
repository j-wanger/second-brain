---
name: Flag skill descriptions that overlap or lack a trigger phrase
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Lint skill descriptions: flag pairs whose TF-IDF similarity is 0.50 or more as likely to co-activate, and descriptions with no activation phrase such as "use when" or "invoke when".

## Sources
- sources/repos/redhat-community-ai-tools__harness-eval.md: analysis/triggers.py; threshold not calibrated in the note (unmeasured)

## History
- 2026-11-18 b152: created from the harness-eval repo study
