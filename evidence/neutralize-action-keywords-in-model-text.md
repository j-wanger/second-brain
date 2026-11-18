---
name: Neutralize action keywords in model-written text
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Before posting model-written pull request text, accept only the expected fields within length caps and rewrite issue-closing keywords to a neutral word, so only the workflow's own closing line can close an issue.

## Sources
- sources/repos/ccusage__ccusage.md: contribution-gate requests.nu; title at most 240 characters, body at most 20000 (unmeasured)

## History
- 2026-11-17 b118: created from the ccusage repo
