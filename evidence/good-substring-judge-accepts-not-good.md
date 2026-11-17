---
name: A selection judge parsed by substring accepted "not good"
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
Read in code, an evolutionary coding system accepted a child whenever "good" appeared in the judge's lowercased reply, so a reply of "not good" counted as accepted.

## Sources
- notes/items/arxiv-org-abs-2506-02049.md: EvoGit `llm_diff_compare`; inferred from reading the code, not run

## History
- 2026-11-17 b76: created from EvoGit
