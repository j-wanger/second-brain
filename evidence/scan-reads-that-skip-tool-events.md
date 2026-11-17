---
name: Scan file reads that raise no tool event
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Files can enter context without a pre-tool event, such as an @-mentioned file in a prompt or a cat command; parse those into extra file-read payloads and scan the files too.

## Sources
- sources/repos/GitGuardian__ggshield.md: hooks.py; the only scenario its authors knew of; unmeasured

## History
- 2026-11-17 b94: created from the ggshield AI-hook repo note
