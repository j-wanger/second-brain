---
name: Each fixed context policy failed somewhere on a synthetic benchmark
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
  - {to: raw-value-summary-key, as: evidence+}
---
On a synthetic context benchmark, every fixed policy failed some task: summaries lost verbatim facts, and append-only agents could not evict data or edit state in place.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: ContextBench, Section 3; synthetic

## History
- 2026-11-16 b30: created from Context Language Models
