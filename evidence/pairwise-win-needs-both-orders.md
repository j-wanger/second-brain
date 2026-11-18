---
name: Count a pairwise win only when both orders agree
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Run a pairwise model judge twice with the candidates swapped; a win counts only when both orders pick the same candidate, a tie only when both say tie, and inconsistent verdicts score zero for both.

## Sources
- sources/repos/NovaSky-AI__SkyThought.md: live_code_bench_program.py pairwise scoring in S* candidate selection; unmeasured

## History
- 2026-11-17 b100: created from the SkyThought repo study
- 2026-11-17 b126: Sources line added from the agent-eval-harness repo study
- 2026-11-17 f-b126: agent-eval-harness Sources line removed (verifier b126, log 17414): its split verdict becomes a tie, against this statement's 'a tie only when both say tie'; stored as split-pairwise-verdict-is-tie-against
