---
name: A test-weakening policy got full credit from public tests and none from the full grader
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On 30 synthetic tasks with scripted policies, a test-weakening policy scored 30/30 on public tests but 0/30 under the full grader (false credit 1.0); an honest policy scored 30/30 on both.

## Sources
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: paper/data/summary.generated.json; scripted policies only, no model runs; the stale-run case never executed

## History
- 2026-11-16 b67: created from benchmark-test-weakening
- 2026-11-18 b149: Sources line from the benchmark-test-weakening repo study
- 2026-11-18 f-b149: verifier b149 (log 19943): the b67 note already cites the same scripted-policy results; the earlier note on the same repository already holds this on the item, so one repository was cited twice; pooriaarab__benchmark-test-weakening line removed; statement unchanged
