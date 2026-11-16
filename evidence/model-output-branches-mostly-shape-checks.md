---
name: "Branches on model output were mostly shape checks; free text was covered worst"
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Of 700 hand-labelled branches on model output, 47% were presence or shape checks and only 25.6% had every outcome covered; schema-bound tool payloads were covered best, free text and accumulated state worst.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: hand-labelled sample from ten projects

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
