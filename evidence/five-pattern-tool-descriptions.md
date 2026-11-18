---
name: Write tool descriptions to five patterns, including when not to use the tool
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Write each tool description to cover five patterns: selection scope including when not to use the tool, cross-tool dependencies, output description, parameter constraints, and cross-parameter dependencies.

## Sources
- notes/items/arxiv-org-abs-2602-20426.md: Trace-Free+ Appendix C, Table 7; original descriptions covered under 12% of tools in any pattern, the rewriter 97.2% on scope and 94.2% on parameter constraints; coverage, not correctness
- sources/repos/anthropics__skills.md: prompt-audit.md: the most common tool-description failure is under-description; write a precise contract and move worked examples to skills (unmeasured)

## History
- 2026-11-17 b80: created from Trace-Free+
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
