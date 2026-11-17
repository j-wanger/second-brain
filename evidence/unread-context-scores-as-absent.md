---
name: Score a context element the agent never read as absent
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Before scoring a context element given to an agent, log whether the agent actually read it; an element it never read scores as absent. The note's inference, untested.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: drawn from weak-model agents answering without opening the file
- notes/items/opentelemetry-io-docs-specs-semconv-gen-ai-gen-ai-agent-spans.md: the note's proposal: log skill loads and skill-resource reads as tool spans, separating an element present but never read from one read that did not help

## History
- 2026-11-16 b59: created from MemoryTax
- 2026-11-17 b69: attached the OpenTelemetry GenAI span conventions
