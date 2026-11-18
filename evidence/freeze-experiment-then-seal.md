---
name: Freeze the experiment at start and seal it before the test split
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
  - {to: holdout-matches-the-claim, as: technique}
---
Snapshot config, task lists, runtime sources and harness API at start and refuse any later change. Run the test split only after every round has a decision, then seal the best and refuse further decisions.

## Sources
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: freeze_experiment writes experiment.json; a change needs a new output folder; training-seal.json locks the best
- notes/items/arxiv-org-abs-2611-01043.md: the runner stops if the evaluation set's SHA-256 differs from the sealed value and is not in the deviations log, and refuses to overwrite an output
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter's unseeded, unversioned file-wide prompt makes mutant sets unrepeatable; generate once, freeze and version the set
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: loops/l45.py and loop_policy.py: only the final selected checkpoint may be tested after all decisions; selection is written as validation, never test
- sources/repos/THU-Agent__continual-harness-evolution.md: selection is validation-only; test runs at an explicit finalization that blocks more evolution under that run name, operational isolation, not access control

## History
- 2026-11-16 b21: created from DSH harness evolution
- 2026-11-16 b43: Sources line from Dependable Agents Need Hard and Fuzzy Rules; statement unchanged
- 2026-11-17 b70: Sources line added, from Mutahunter
- 2026-11-17 b95: Sources line from the dsh-harness-evolution repo study
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-18 b157: Sources line from the Meta-Harness repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20898): Meta-Harness repo line removed: the THU-Agent line already cites the vendored copy of the same finalize code; a stray blank line inside the Sources list also removed; statement unchanged
