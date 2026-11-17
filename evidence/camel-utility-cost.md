---
name: A by-design injection defense cost some task completion
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
On AgentDojo, a system that separates planning from untrusted data and checks tool calls against provenance completed 77% of tasks with what its authors call provable security, against 84% undefended.

## Sources
- notes/items/arxiv-org-abs-2503-18813.md: the CaMeL paper's headline; per-suite numbers not checked by the note; the research code is unmaintained

## History
- 2026-11-17 b71: created from CaMeL
