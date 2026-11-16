---
name: A model's verdict must cite its evidence, checked by code
aliases: [quote binding, verbatim evidence check, admissible evidence IDs]
kind: pattern
parent: derived-knowledge-checkable-against-origin
hubs:
  - {hub: agent-verification, edge: used_for, part: "making a model judge's verdict checkable", conditions: "the evidence is text or an event log the code can search", evidence: "TellOnce event_obligations design; MemSecBench evidence-pack judge, 90.6-91.8% agreement with two annotators; neither isolates the binding effect", cost: "a string search per quote"}
  - {hub: agent-grounding, edge: used_for, part: "keeping a judge from citing evidence that does not exist", conditions: null, evidence: "same", cost: null}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "code verifies the quotes and computes ordering verdicts; the model only finds evidence"}
---
Applied to a model judge: it cites evidence with each claim (verbatim quotes or evidence IDs), code confirms each citation exists and is admissible, and verdicts code can compute (such as ordering) come from code.

## Implementations
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce validate_facts rejects a judgment whose quotes are not in the cited event; resolve computes "statement before first action" from event sequence numbers
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench gives the judge a per-checkpoint evidence pack; it may cite only admissible evidence IDs, and code gates admissibility, ordering and completeness

## History
- 2026-11-15 b3: created from TellOnce as a child of derived-knowledge-checkable-against-origin
- 2026-11-15 b3: refined with MemSecBench; widened from quotes to any checkable citation (evidence IDs) plus an admissibility gate; name changed from quote to cite
