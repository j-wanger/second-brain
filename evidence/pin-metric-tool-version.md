---
name: Pin the metric tool's version across compared runs
kind: technique
attached_to:
  - {to: state-the-score-definition, as: technique}
---
Pin the version of the tool that computes a score when comparing runs, because rule changes in the tool make its scores incomparable across versions.

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: the bench pins its checker version because rule changes made verbosity incomparable across runs
- notes/items/gh-nicobailon-pi-subagents.md: a grading harness built on a dependency pushed daily would confound the effect under test with version drift (unmeasured)
- notes/items/gh-sprocketlab-slop-code-bench.md: the harness pins scb-check==0.1.3 and records the version with every checkpoint
- notes/items/parsimony-lasu-dev.md: each record carries the analyzer commit, the Python version and hashes of its patches and results (unmeasured)
- notes/items/epoch-ai-benchmarks-swe-bench-verified-review.md: Epoch's rubric disqualifies a benchmark whose scorer or ground truth changes without a version bump
- notes/items/gh-berriai-litellm.md: a live-fetched price map drifts between runs; force the bundled copy, record its blob id
- notes/items/gh-ethz-spylab-agentdojo.md: a fixed task gets a new benchmark version; old ones stay loadable
- notes/items/arxiv-org-abs-2603-24755.md: the main repo pins SCB_CHECK_VERSION in its checkpoint driver because rule-set changes make verbosity incomparable
- notes/items/gh-godagoo-slopcheck-deslop.md: the callable definition and rule-pack version are stamped into every result, and delta refuses to compare across definitions
- notes/items/gh-testing-library-jest-dom.md: accessible-name results depend on the dom-accessibility-api version, so an upgrade can change grades; pin it if used in grading
- sources/repos/alibaba__skill-up.md: changelog warns corrected scoring lowers scores for unchanged inputs; compare across versions with that in mind
- sources/repos/hamelsmu__evals-skills.md: pin each LLM judge to a dated model snapshot, not a floating alias, and re-validate after a prompt or model change

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b14: Sources line from pi-subagents; statement unchanged
- 2026-11-16 b15: Sources line from the SlopCodeBench repo study
- 2026-11-16 f-b15: Sources line from Parsimony, moved from record-harness-version (verifier b15)
- 2026-11-16 b20: Sources line from Epoch AI's SWE-bench Verified review
- 2026-11-16 b21: Sources line from LiteLLM; statement unchanged
- 2026-11-16 b21: Sources line from AgentDojo; statement unchanged
- 2026-11-16 b51: Sources line from the SlopCodeBench paper; statement unchanged
- 2026-11-16 b60: Sources line from slopcheck-deslop; statement unchanged
- 2026-11-17 b80: Sources line from jest-dom
- 2026-11-17 b112: Sources line from the skill-up repo study
- 2026-11-17 b128: Sources line from the slopcheck repo study
- 2026-11-17 b130: Sources line from the evals-skills repo study
- 2026-11-17 f-b128: slopcheck repo-study Sources line moved to pin-one-metric-definition (verifier b128, log 17821): it speaks only of the callable definition, not a tool or rule-pack version
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
