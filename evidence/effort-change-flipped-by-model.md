---
name: Raising reasoning effort moved strict passes in both directions
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Raising reasoning effort from medium to xhigh changed strict passes 28 to 25 (4.22x cost), 30 to 26 (2.11x) and 29 to 32 (2.91x) across three models. One run per setting; a 3-checkpoint gap gives sign-test p = 0.25.

## Sources
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: SlopCodeBench post; the p-value is the note's own computation; the post itself says single runs cannot isolate effort
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: the repo's benchmark essay, read separately: medium effort beat XHigh for two of three models at 2-4x lower cost; single runs cannot rule out noise

## History
- 2026-11-16 b14: created from the SlopCodeBench post
- 2026-11-16 b60: Sources line from the HumanLayer essays repo; statement unchanged
- 2026-11-17 b131: Sources line from the advanced-context-engineering repo study
- 2026-11-18 f-b131: humanlayer__advanced-context-engineering-for-coding-agents line removed (verifier b131, log 18149): a third source line for the same effort table of the same repository counts one result again
