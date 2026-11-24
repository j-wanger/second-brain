---
name: Write tool descriptions to five patterns, including when not to use the tool
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Write each tool description to cover five patterns: selection scope including when not to use the tool, cross-tool dependencies, output description, parameter constraints, and cross-parameter dependencies.

## Sources
- notes/items/arxiv-org-abs-2602-20426.md: Trace-Free+ Appendix C, Table 7; original descriptions covered under 12% of tools in any pattern, the rewriter 97.2% on scope and 94.2% on parameter constraints; coverage, not correctness
- bound: sources/repos/YawLabs__ctxlint.md: a tool description stopped naming sibling tools, since names rot on rename and invite pattern-matching on descriptions over reading each tool's own definition; it now states scope only (unmeasured)

## History
- 2026-11-17 b80: created from Trace-Free+
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
- 2026-11-17 f-b114: anthropics/skills Sources line removed (verifier b114, log 16074): the source never gives the five named patterns; moved to tool-interface-is-context
- 2026-11-23 b180: bound from the ctxlint repo study's dropped cross-tool naming (removal lens, note item 13); statement unchanged
