---
name: A note is a bet on future usefulness
aliases: [outcome-based memory pruning, utility-scored memory]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "what to store and what to retire", conditions: "score by outcomes of later tasks that used the note, not by how often it was retrieved", evidence: "article; Memory-management study: history-based deletion EHRAgent 38.7 to 42.1, CIC-IoT 85.4 to 89.6; memory 1,012 to 248 records at 42.3", cost: "a ledger join from outcomes to notes used"}
relations:
  - {to: experience-copying, type: supports, why: "pruning removes records that mislead the tasks that copy them"}
---
Each note is a prediction that it will be useful later. A few well-chosen notes beat many, and later outcomes settle the bet: retire notes whose use leads to bad results.

## Implementations
- Article: notes framed as predictions
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study charges each task's outcome to the record it retrieved and deletes low scorers after n uses
- notes/items/arxiv-org-abs-2508-06433.md: Memp keeps hit and success counts per procedure and deletes any with 3+ hits under 50% success; more retrieved items help, plateau, then hurt
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: utility rises, peaks, then falls as lessons accumulate; pruning whole entries beat append-only (64.0 vs 50.0)
- child: gate-writes-by-expected-lifespan (the bet placed at write time: skip what is unlikely to be needed)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with the memory-management study; added "outcomes settle the bet", since it shows the bet can be scored and that retrieval frequency is a poor proxy
- 2026-11-15 b2: refined with Memp; statement unchanged; a second outcome-scored retirement rule, and its retrieval-count curve supports 'few beat many'
- 2026-11-15 b2: refined with the memory-collapse study; statement unchanged; pruning measured as a gain
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: gate-writes-by-expected-lifespan placed as child (PerMemBench)
