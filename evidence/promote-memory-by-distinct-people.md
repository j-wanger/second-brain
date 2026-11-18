---
name: "Promote a lesson to shared memory only on distinct people and checked facts"
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Save each lesson as personal first. A periodic curator promotes it to shared memory only by counting distinct people, keeps any disputed preference personal, checks facts against the repo, CI or a merged change, and never sees the source thread.

## Sources
- notes/items/gh-langchain-ai-open-swe.md: Open SWE memories/curator.py; the curator is a model judge
- sources/repos/langchain-ai__open-swe.md: openswe/memories/store.py and the curator wake prompt; a daily curator counts people and dissent and treats memories as claims, not instructions; unmeasured

## History
- 2026-11-16 b28: created, from Open SWE
- 2026-11-18 b137: Sources line from the open-swe repo study
