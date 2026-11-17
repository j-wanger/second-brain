---
name: One analyzer alone beat the full four-analyzer verifier
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
On 29 samples, a code verifier's correctness analyzer alone scored 75.9%, all four analyzers 72.4%, and the best pair 79.3%; the headline +39.7 points averaged configurations by analyzer count, including ones without the correctness analyzer.

## Sources
- sources/repos/ShreshthRajan__codex-verify.md: ablation tables; one deterministic run; configurations without the correctness analyzer score 17.2-24.1%; the repo states none of this as a limit

## History
- 2026-11-17 b105: created from the codex-verify repo study
