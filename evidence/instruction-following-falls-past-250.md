---
name: Instruction following fell sharply between 250 and 500 instructions
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On keyword-inclusion instructions graded by regex, o3-high followed 98.2, 97.8 and 62.8 percent at 100, 250 and 500 instructions; claude-3.7-sonnet 94.8, 72.9 and 52.7 percent.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: IFScale (arXiv 2507.11538), 20 models; the authors say results may not carry over to complex instructions and give no safe count

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post, checked against the IFScale paper
