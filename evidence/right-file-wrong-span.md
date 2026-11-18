---
name: Agents found the right file but not the right lines
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
On trace-to-code samples an agent's final-file recall was 0.8960 but its line F1 0.0312; 36 samples selected a gold file with zero line overlap.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: v1_4_paper_claims.md; one run over 101 samples; line metrics are conservative because many logged reads are whole-file

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
