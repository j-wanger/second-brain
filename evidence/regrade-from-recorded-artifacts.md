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
- notes/items/gh-githubnext-testpilot.md: TestPilot's replay mode records model responses so a run is re-graded without new model calls
- notes/items/neurips-cc-virtual-2026-172887.md: old agent runs are kept and re-graded under the hardened scorer, so hardening needs no new agent runs
- notes/items/gh-ukgovernmentbeis-inspect-ai.md: Inspect AI rescores a finished log with new scorers, append or overwrite, without rerunning the agent or importing the task file; no input-manifest check
- notes/items/arxiv-org-abs-2609-11028.md: BenchShield seals a run's events, manifests and verifier-input manifest into a bundle; the integrity checker is a pure function of it, so archived runs are re-judged with no agent rerun
- +1 more like these: sources/repos/harbor-framework__harbor.md (later study: an updated verifier regrades recorded artifacts with no agent environment, credentials or agent cost; task semver decides reuse, regrade or rerun)
## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 f-b18: BenchShield added as a source, merged in from integrity-check-from-sealed-bundle (verifier b18: same technique; the source does record a verifier-input manifest)
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-16 f-b21: SWE-sweep Sources line removed (verifier b21: it stores verdicts so a bug can be dropped from the aggregate; no verifier runs again); moved to preregister-runs-keep-failures
- 2026-11-16 b24: gained a Sources line from Inspect AI
- 2026-11-16 b24: gained a Sources line from Red-Teaming the Grader
- 2026-11-16 b57: Sources line from the TestPilot repo study
- 2026-11-16 f-b57: '; no input-manifest check' dropped from the TestPilot Sources line (verifier b57, log 8700): the note never mentions a manifest
- 2026-11-17 b130: Sources line from the Harbor repo study
- 2026-11-17 f-b130: the empty Harbor repo-study Sources line filled with what the study shows (verifier b130, log 17968); statement unchanged
- 2026-11-17 f-b130: the Harbor repo-study line kept as a +1 more line, since the six counted Sources lines leave no room under the cap
