---
name: Regrade a recorded run without rerunning the agent
aliases: [regrade from the record]
kind: technique
attached_to:
  - {to: fork-state-per-stage, as: technique}
---
Store each run's copied-out artifacts, then score it again with a new verifier without rerunning the agent. Allow it only if the new verifier's declared inputs appear in the recorded manifest, and never modify the record.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's regrade command runs a new separate verifier against a recorded trial
- notes/items/arxiv-org-abs-2609-11028.md: BenchShield seals a run's events, manifests and verifier-input manifest into a bundle; the integrity checker is a pure function of it, so archived runs are re-judged with no agent rerun

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 f-b18: BenchShield added as a source, merged in from integrity-check-from-sealed-bundle (verifier b18: same technique; the source does record a verifier-input manifest)
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-16 f-b21: SWE-sweep Sources line removed (verifier b21: it stores verdicts so a bug can be dropped from the aggregate; no verifier runs again); moved to preregister-runs-keep-failures
