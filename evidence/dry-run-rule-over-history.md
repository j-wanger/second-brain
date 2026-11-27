---
name: "A labelling rule can be replayed over history before it acts"
aliases: [query mode, dry run on past data]
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
Replaying a labelling rule over past records without acting, explaining changed labels, can check its decisions before live use; live consequences need suitable evidence.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: watchflakes query mode runs one pattern over history without posting; proposed for replaying a rerun rule over past red runs
- notes/items/gh-primefoldtools-andon.md: a pipe guard and a claim grammar replayed over recorded Bash calls before shipping; promotion proposed on a numeric bar
- notes/items/gh-bekirefeoglu-proof-of-green.md: a status command replays the session ledger and prints the verdict the stop gate would give, changing nothing
- notes/items/arxiv-org-abs-2606-00198.md: BAGEN runs the agent unconstrained, then replays each logged prefix to a separate estimator offline, so stop rules are scored before going live
- sources/repos/clirimajeti__eslint-pattern-rules.md: try-rule.mjs runs one generated rule over the real codebase with the project's ESLint, config untouched; every hit is accounted for as a violation or a rule bug before reporting

## History
- 2026-11-16 b8: created from Go's watchflakes
- 2026-11-16 b38: Sources line from Andon
- 2026-11-16 b44: Sources line added from proof-of-green
- 2026-11-16 b67: Sources line from BAGEN
- 2026-11-17 b119: Sources line from the eslint-pattern-rules repo study; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to stage-harness-change-live (consolidation): runs a new rule without acting before it goes live, a pre-live stage
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
