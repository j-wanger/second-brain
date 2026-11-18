---
name: Instruction following fell sharply between 250 and 500 instructions
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On keyword-inclusion instructions graded by regex, o3-high followed 98.2, 97.8 and 62.8 percent at 100, 250 and 500 instructions; claude-3.7-sonnet 94.8, 72.9 and 52.7 percent.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: IFScale (arXiv 2507.11538), 20 models; the authors say results may not carry over to complex instructions and give no safe count
- notes/items/arxiv-org-abs-2507-11538.md: the paper itself, Table 1: also gemini-2.5-pro 98.4, 84.8, 68.9; claude-sonnet-4 94.4, 77.2, 42.9; gpt-4.1 95.4, 74.0, 48.9 at 100, 250, 500; keyword inclusion only, accuracy scored on accepted outputs
- sources/repos/distylai__distylai.github.io.md: the repo's results.csv: o3 (high) 97.8 then 62.8 at 250 and 500, gemini-2.5-pro-preview 68.9 at 500; 5 runs per level, accepted outputs only

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post, checked against the IFScale paper
- 2026-11-16 b58: Sources line from the IFScale paper itself; statement unchanged
- 2026-11-17 b122: Sources line from the IFScale repo note
