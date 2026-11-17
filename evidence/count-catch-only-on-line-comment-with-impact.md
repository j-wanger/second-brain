---
name: Count a bug caught only by a line comment naming code and impact
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Count a labelled bug as caught only when a line-level comment names the faulty code and explains the impact; summary-only mentions, generic test suggestions and wrong-file comments do not count.

## Sources
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: matching done by three LLM judges from different families, two of three decide

## History
- 2026-11-16 b48: created from Tenki's per-bug reviewer benchmark
