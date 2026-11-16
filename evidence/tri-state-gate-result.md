---
name: "A gate returns pass, hard fail or inconclusive"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A test gate returns one of three results: pass, hard fail (an assertion or test error), or inconclusive (timeout, collection error, infrastructure), so harness noise never enters the fail counts.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: one repo's hidden-test gate; read, not run. named-infra-failure-classes counts timeouts as failures instead
- notes/items/arxiv-org-abs-2608-13867.md: Ch 6.4: verdicts are accepted, rejected or indeterminate; indeterminate means a retry, and a pass for one version is never inherited by the next
- notes/items/gh-bugyal-skeptic.md: full disk, memory kill, blocked network or control error become ERROR, not a fail
- notes/items/gh-cuhk-shenzhen-se-utboost.md: proposed: a test that errors at collection on one implementation is scored apart from one that asserts and fails (inferred; measure first)
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: infra errors are recorded apart and never count as passes; reruns skip finished trials
- notes/items/gh-simple-agent-lab-rsihub.md: typed outcomes (complete, candidate invalid, infrastructure failed, timeout, cancelled, missing) keep infra failures out of candidate failures
- notes/items/gh-bugyal-skeptic.md: full disk, memory kill, blocked network or control error become ERROR; a failed oracle with network-unreachable output is ERROR unless the task is offline, while a passing nop still stands
- notes/items/gh-cuhk-shenzhen-se-utboost.md: proposed: a collection error is scored apart from an assertion failure (inferred; measure first)
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: infra errors are recorded apart and never count as passes; reruns skip finished trials
- notes/items/gh-zlab-princeton-sweeper-bench.md: uncertain is infrastructure only, retried, never a pass
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench: a collection error can count as a catch; proposed
- notes/items/arxiv-org-abs-2608-15188.md: verdict.py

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
