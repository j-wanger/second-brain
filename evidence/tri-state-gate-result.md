---
name: "A gate returns pass, hard fail or inconclusive"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A test gate returns one of three results: pass, hard fail (an assertion or test error), or inconclusive (timeout, collection error, infrastructure), so harness noise never enters the fail counts.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: one repo's hidden-test gate; read, not run
- notes/items/arxiv-org-abs-2608-13867.md: Ch 6.4: accepted, rejected or indeterminate; indeterminate means a retry
- notes/items/gh-bugyal-skeptic.md: full disk, memory kill, blocked network or control error become ERROR, not a fail
- notes/items/gh-cuhk-shenzhen-se-utboost.md: proposed: a collection error is scored apart from an assertion failure (inferred; measure first)
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: infra errors recorded apart, never passes
- notes/items/gh-simple-agent-lab-rsihub.md: typed outcomes keep infrastructure failures out of candidate failures
- notes/items/gh-zlab-princeton-sweeper-bench.md: uncertain is infrastructure only, retried, never a pass
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench: a collection error can count as a catch; proposed
- notes/items/arxiv-org-abs-2608-15188.md: verdict.py: skips and harness errors get their own verdicts
- notes/items/gh-eth-sri-testsuitebench.md: generated_suite_quality.py: a never-ran evaluation aborts, apart from failures
- notes/items/arxiv-org-abs-2608-28281.md: infrastructure failures logged apart from task failures; invalid output not retried
- notes/items/arxiv-org-abs-2610-04921.md: setup failures kept apart from assertion failures; only setup failures are repaired
- notes/items/github-blog-changelog-2026-10-14-github-actions-workflow-lockfiles-in-public-pre.md: gh-actions-lock exits 0 clean, 1 blocking findings, 2 the tool itself failed; a transient API error yields unknown, not fail
- notes/items/arxiv-org-abs-2606-15689.md: the Martian review benchmark's judge turns a timeout or JSON parse failure into an explicit error, counted apart from non-matches and retried on resume
- sources/repos/HarminChee__WitnessGym.md: outcomes classed as timeout, harness failure, no tests, pass, compile error, test failure or other; only a semantic test failure counts as triggering the bug
- sources/repos/VectorSpaceLab__AgentSWE.md: each executed case is infrastructure_invalid, unresolved, candidate_zero or scoreable; a candidate zero needs evaluator-observed attribution evidence, and only scoreable or candidate_zero outcomes consume a round
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/gate.py returns INDECISIVE, not a rejection, when too few val tasks produced a valid score, since the evaluation then measured the infrastructure

## History
- 2026-11-16 b14: created from the ExecCritic repo
- 2026-11-16 b18: Sources line from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b21: Sources line from skeptic; statement unchanged
- 2026-11-16 b21: Sources line from the UTBoost repo; statement unchanged
- 2026-11-16 b22: Sources line from lgtm-agent-eval-harness
- 2026-11-16 b23: Sources line from RSIHub; skeptic gloss shortened for room; statement unchanged
- 2026-11-16 b24: gained a Sources line from SWEeper-Bench; utboost gloss shortened for room, content kept
- 2026-11-16 b25: Sources line from SWT-Bench; skeptic line shortened for room
- 2026-11-16 b26: Sources line from the Claude-authored tests study; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 3 lines counted (duplicate skeptic, UTBoost and lgtm lines merged; four shortened)
- 2026-11-16 b27: Sources line from TestSuiteBench; one earlier gloss tightened to fit the body cap
- 2026-11-16 b42: source added from the runtime-controller benchmark
- 2026-11-16 b42: source added from the LLM-dependent harness testing paper
- 2026-11-16 b66: Sources line added from the workflow-lockfiles study
- 2026-11-17 b82: Sources line from the LLM code review bake-off (Martian judge code)
- 2026-11-17 b94: Sources line from the WitnessGym repo note
- 2026-11-17 b108: Sources line from the AgentSWE repo
- 2026-11-18 b156: Sources line from the cap-evolve repo study
