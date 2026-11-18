---
name: "Judge a change by its measured effect, not its stated motive"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea judge-a-change-by-its-measured-effect, its lines kept verbatim"
---
Count one as effective only when a measure shows the effect, and check first that the measure can see that kind of fix.

## Sources

- notes/items/ampcode-com-news-todos-are-done.md: a vendor's scaffold-removal posts carry no ablation numbers, so they are not evidence a cut is safe; one's own run logs are (unmeasured)
- sources/repos/BoundaryML__baml.md: a release-notes prompt forbids treating a passing compile check or a noisy benchmark as proof that a crash is fixed or a release improved (unmeasured)
- sources/repos/LiveCodeBench__LiveCodeBench.md: second study of the repo: the lite set pruned many test cases, claimed to give similar estimates much faster, with no measure shown (unmeasured, the case to avoid)
- notes/items/arxiv-org-abs-2611-04456.md: a study of skill edits labels why each commit was made, then runs two scanners before and after each security-motivated commit to see whether the risk they report changed
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: an adopted change does not make its stated cause true, and delivered text experience is not changed behaviour; judge experience by whether it changes the next round's decisions (unmeasured)
- notes/items/gh-livecodebench-livecodebench.md: a lite set prunes many hidden tests for speed, with the authors saying estimates stay similar but no per-problem proof; measure the score change before adopting a pruned set (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: a harness that freezes upstream output, pins a model, fixes a seed or stubs a service cannot measure a change to that variable, and reports a normal-looking null instead of an error (unmeasured)
## History
- 2026-11-18 c: demoted from idea judge-a-change-by-its-measured-effect: 'count one as effective only when a measure shows the effect' applies grade-by-world-evidence's 'judge by resulting state first' to purposed changes; checking 'that the measure can see that kind of fix' is the extra condition it adds.
