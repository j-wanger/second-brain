---
name: A test-weakening policy got full credit from public tests and none from the full grader
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On 30 synthetic tasks with scripted policies, a test-weakening policy scored 30/30 on public tests but 0/30 under the full grader (false credit 1.0); an honest policy scored 30/30 on both.

## Sources
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: paper/data/summary.generated.json; scripted policies only, no model runs; the stale-run case never executed
- sources/repos/pooriaarab__benchmark-test-weakening.md: paper macros: 11 scripted policies, 660 episodes; expected-answer rewriting 100.0% public-test success, 0.0% full; reference repair 100.0% full; Wilson intervals over 30 tasks

## History
- 2026-11-16 b67: created from benchmark-test-weakening
- 2026-11-18 b149: Sources line from the benchmark-test-weakening repo study
