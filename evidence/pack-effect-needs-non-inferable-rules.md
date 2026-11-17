---
name: Injected rules showed an effect only when the repo could not reveal them
kind: finding
attached_to:
  - {to: note-what-the-record-lacks, as: evidence+}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Injected project rules showed an effect only when not inferable from the repo: 3/3 with against 0/3 without on every model, but 3/3 against 3/3 for inferable rules. Token effect split by model: 12–41% fewer or 9–31% more.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: two rounds, 4 models, 18 pairs and arms; the authors call a single pair per model direction only; an early no-cost reading was a one-model effect that replication overturned

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
