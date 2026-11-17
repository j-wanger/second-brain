---
name: Deleting facts from a spec cut pass rates even with a clarify loop
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
On ClarifyCodeBench, every model lost 7.8 to 19.8 pass@1 points against the full spec even with a clarify loop (GPT-5 thinking 52.5 to 41.1); one deleted sentence or sample could flip correct code to wrong.

## Sources
- notes/items/arxiv-org-abs-2607-00711.md: tables 3-4 and section 5.5; one temperature-0 run, no intervals; the full-spec baseline may have run on a subset of about 80 tasks

## History
- 2026-11-16 b56: created from ClarifyCodeBench
