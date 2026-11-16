---
name: Multiple choice hides failures that open answers show
aliases: [open generation over MCQ]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "choosing the answer format to score", conditions: "open output needs a grader; keep it exact (planted tokens, tests) where possible", evidence: "PERMA: MCQ accuracy hides memory problems that open generation exposes (paper claim; table labels partly mismatched)", cost: "a grader for open output"}
relations:
  - {to: planted-ground-truth, type: supports, why: "planted known items let open output be scored exactly"}
---
Score the agent on the kind of output it gives in real use, not on picking among offered options. Choices hint at the answer and hide failures that open output exposes.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA builds MCQ options from three binary aspects and also runs open interactive generation; the open mode reveals failures MCQ hides

## History
- 2026-11-15 b2: created from PERMA
