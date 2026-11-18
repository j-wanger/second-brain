---
name: Replay recorded fixtures with fresh ids, shifted times and a per-run namespace
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
For tasks that read an external service, replay pre-recorded fixtures into it with new ids, timestamps shifted so the earliest is 5 minutes ago, and every resource named by run id, so each run sees known data in isolation.

## Sources
- sources/repos/langchain-ai__skills-benchmarks.md: scaffold/python/external_data_handler.py; resources named bench-{type}-{run_id}; unmeasured

## History
- 2026-11-18 b137: created from the skills-benchmarks repo study
