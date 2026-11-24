---
name: "A static verifier failed nearly every merged reference fix"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Run on the merged reference patches of 300 benchmark issues, a static multi-analyzer code verifier returned FAIL on 297 (99.3%) and PASS on 2; an earlier 50-issue run failed 98.0%.

## Sources
- sources/repos/ShreshthRajan__codex-verify.md: the reports do not say the input is the reference fix; the evaluator code reads it; read as a false-alarm rate only if those fixes are correct; single run each

## History
- 2026-11-23 b177: created from codex-verify note item 5 (measurement lens)
