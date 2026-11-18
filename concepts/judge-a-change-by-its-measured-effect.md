---
name: Judge a change by its measured effect, not its stated motive
aliases: [security intent is not security effect, motive is not effect]
kind: principle
parent: grade-by-world-evidence
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: check-the-scoring-instrument, type: borrows_from, why: "an unchanged measure may mean the instrument cannot see the fix, not that the fix failed"}
status: dropped
demoted_to: judge-a-change-by-its-measured-effect
---
Applied to changes made for a stated purpose, such as a security fix: count one as effective only when a measure shows the effect, and check first that the measure can see that kind of fix.

## Implementations
- notes/items/arxiv-org-abs-2611-04456.md: a study of skill edits labels why each commit was made, then runs two scanners before and after each security-motivated commit to see whether the risk they report changed
- notes/items/gh-livecodebench-livecodebench.md: a lite set prunes many hidden tests for speed, with the authors saying estimates stay similar but no per-problem proof; measure the score change before adopting a pruned set (unmeasured)
- notes/items/ampcode-com-news-todos-are-done.md: a vendor's scaffold-removal posts carry no ablation numbers, so they are not evidence a cut is safe; one's own run logs are (unmeasured)
- sources/repos/BoundaryML__baml.md: a release-notes prompt forbids treating a passing compile check or a noisy benchmark as proof that a crash is fixed or a release improved (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: a harness that freezes upstream output, pins a model, fixes a seed or stubs a service cannot measure a change to that variable, and reports a normal-looking null instead of an error (unmeasured)
- sources/repos/LiveCodeBench__LiveCodeBench.md: second study of the repo: the lite set pruned many test cases, claimed to give similar estimates much faster, with no measure shown (unmeasured, the case to avoid)

- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: an adopted change does not make its stated cause true, and delivered text experience is not changed behaviour; judge experience by whether it changes the next round's decisions (unmeasured)

## History
- 2026-11-17 f-b64: created (verifier b64, log 9911): b64's store_gap said no idea states that a change made for a motive must show its effect on a measure, which makes the outcome new; security-commits-rarely-cut-scanned-risk moved here from compare-like-windows
- 2026-11-17 f-fix-b67: the replay-before-enabling line replaced (verifier fix-b67, log 10949): it restated the technique replay-scanner-on-labelled-history from the same note and was the note's plan for its own hook; the line now states what the paper did; statement unchanged
- 2026-11-17 b77: refined with LiveCodeBench; statement unchanged
- 2026-11-17 b82: refined with Amp's TODOs-are-done post; unmeasured-cut-reversed (evidence+) attached; statement unchanged
- 2026-11-17 b90: refined with the BAML repo; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b95: gains-without-planned-repair (evidence+) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the dsh-harness-evolution repo study
- 2026-11-17 b98: refined with a second LiveCodeBench repo study; statement unchanged
- 2026-11-17 f-b95: frozen-outcome-predictions (technique) attached (verifier b95, log 13972); statement unchanged
- 2026-11-18 c: demoted to technique judge-a-change-by-its-measured-effect on grade-by-world-evidence: 'count one as effective only when a measure shows the effect' applies grade-by-world-evidence's 'judge by resulting state first' to purposed changes; checking 'that the measure can see that kind of fix' is the extra condition it adds.
