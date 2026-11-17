---
name: Ask the done-judge only when no fresh check passed
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: grade-by-world-evidence, as: technique}
---
Keep a deterministic ledger of file changes and check runs, catching runs that executed zero tests. A check is fresh when it ran after the last change. Ask the model judge only when files changed and no fresh check passed.

## Sources
- notes/items/gh-devmortimer-pi-warden.md: src/done.ts; with no judge there is no done-check
- notes/items/arxiv-org-abs-2610-07289.md: the orchestrator confirms the agent ran the tests last, or reruns them itself
- notes/items/gh-bekirefeoglu-proof-of-green.md: an append-only, sequence-numbered ledger per session; only test runs whose sequence follows the last edit count
- sources/repos/DevMortimer__pi-warden.md: the sent-back reply asks for a check or a plain statement that the work is unverified

## History
- 2026-11-16 b36: created from pi-warden
- 2026-11-16 b42: source added from the low-latency test-repair agent paper
- 2026-11-16 b44: Sources line added from proof-of-green
- 2026-11-16 b45: Sources line from the ActPlane study
- 2026-11-16 f-b45: ActPlane Sources line removed (verifier b45, log 6560): ActPlane has no judge and no zero-test catch; now the technique gate-pass-stamped-after-last-invalidator on bind-check-to-hash
- 2026-11-17 b91: Sources line added, from the pi-warden repository
