---
name: A person makes their own pass before seeing a model's findings
aliases: [human first pass, model as second reader]
kind: process
parent: null
theme: verification
io: {input: "work a person and a model both inspect", operation: "the person inspects first, then reads the model's findings", output: "the person's own findings, checked against the model's"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
When a person and a model both inspect the same work, the person makes their own pass first and uses the model afterwards to review or justify it, not as the first-pass detector.

## Implementations
- notes/items/arxiv-org-abs-2608-21298.md: a requirements-inspection crossover experiment's authors suggest using the model after the human's own pass (Section 5.2); the ordering itself was not tested

## History
- 2026-11-17 f-b84: created (verifier b84, missed, log 12834): b84's store_gap said no idea covers whether a person should make their own pass before seeing model output, which makes the outcome new; people-first-pass-learned-more attached as evidence+; placed in unchecked-verdicts, the closest hub
