---
name: Pin one written definition of a reported measure
kind: technique
attached_to:
  - {to: state-the-score-definition, as: technique}
---
Write one definition of a reported measure where it is read: base commit, folders, exclusions, line kind, and whether tests and fixtures count. Two definitions in force make the number unreproducible.

## Sources
- notes/items/gh-boyter-scc.md: the note's first recommendation, after finding two written definitions and no script computing the measure
- notes/items/gh-ctrf-io-github-test-reporter.md: baseline and current flaky rates use different denominators, so their delta is not meaningful (code reading)
- notes/items/gh-cryer-agent-eval.md: McNemar counts a flip only at the pass^k boundary while the bootstrap counts a 0.5 to 0.0 drop, so two tests on one comparison see different data (code reading)
- sources/repos/godagoo__slopcheck-deslop.md: the README says the callable definition moves the score most; the definition is stamped into every result and delta refuses to compare across definitions (unmeasured)
- sources/repos/kenneth-ge__claybuddy.md: base models were scored risky/(risky+avoided) and the defense risky/(risky+ended_turn), opposite exclusions, and the dropped bucket was the behaviour the defense induces

## History
- 2026-11-16 f-b11: created from the scc study (verifier b11: the brain layer keeps only the general technique; the project recount moved to consumption)
- 2026-11-16 b21: Sources line from ctrf github-test-reporter; statement unchanged
- 2026-11-16 b68: Sources line from agent-eval
- 2026-11-17 f-b128: Sources line from the slopcheck repo study, moved from pin-metric-tool-version (verifier b128, log 17821); statement unchanged
- 2026-11-18 b135: Sources line from the ClayBuddy repo study; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
