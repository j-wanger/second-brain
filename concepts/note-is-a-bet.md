---
name: A note is a bet on future usefulness
aliases: [outcome-based memory pruning, utility-scored memory]
kind: principle
parent: null
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations: []
---
Each note is a prediction that it will be useful later. A few well-chosen notes beat many, and later outcomes settle the bet: retire notes whose use leads to bad results.

## Implementations
- Article: notes framed as predictions
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study charges each task's outcome to the record it retrieved and deletes low scorers after n uses
- notes/items/arxiv-org-abs-2508-06433.md: Memp keeps hit and success counts per procedure and deletes any with 3+ hits under 50% success; more retrieved items help, plateau, then hurt
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: utility rises, peaks, then falls as lessons accumulate; pruning whole entries beat append-only (64.0 vs 50.0)
- notes/items/gh-coldteadotai-abide.md: Abide lists rules checked 20 or more times that never fired, and switches off rules that never decide or fire on 60% of hunks
- notes/items/arxiv-org-abs-2608-14036.md: a skill should stay only if paired runs show it beats its absence, since each adds its own misapplication mode (unmeasured)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with the memory-management study; added "outcomes settle the bet", since it shows the bet can be scored and that retrieval frequency is a poor proxy
- 2026-11-15 b2: refined with Memp; statement unchanged; a second outcome-scored retirement rule, and its retrieval-count curve supports 'few beat many'
- 2026-11-15 b2: refined with the memory-collapse study; statement unchanged; pruning measured as a gain
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: gate-writes-by-expected-lifespan placed as child (PerMemBench)
- 2026-11-16 s2: hub review v2 applied (signed off): hub store-fills-with-the-wrong-things; relations to experience-copying dropped
- 2026-11-16 b5: refined with Abide; statement unchanged; rules as bets, retired when they never fire
- 2026-11-16 b11: refined with the agent-skills study; statement unchanged
- 2026-11-16 b12: futility-stop-count (technique) attached; statement unchanged
- 2026-11-16 b21: shadow-then-rollback (technique) attached from dsh-soul; statement unchanged
