---
name: Put the analysis field before the decision fields in a verdict schema
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
In a typed verdict tool, order the schema so the analysis field comes before the decision ids, so the model reasons before it commits to a choice.

## Sources
- notes/items/gh-alibaba-open-code-review.md: code comment in agent.go: with ids first, the model could not take back a choice in replayed sessions; no counts
- sources/repos/alibaba__open-code-review.md: filter tool's analysis field serialized before comment_ids; replayed sessions with the order reversed kept ids it could not retract
- sources/repos/woraamy__Agent-Context-File-Analysis.md: a GPT-5 content labeller's strict JSON schema puts a step-by-step reasoning field before the enum-constrained label list; no order comparison

## History
- 2026-11-16 b36: created from the ocr repo
- 2026-11-16 f-b36: restated as a technique (field order inside a typed verdict tool), with the replay observation in Sources (verifier b36, log 4892): the observation neither supports nor limits typed tools over text formats; slug kept
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-18 b164: Sources line from the Agent READMEs replication package (labelling schema)
