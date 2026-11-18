---
name: Under many instructions, errors are mostly omissions
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
With up to 500 keyword-inclusion instructions, errors were mostly omissions rather than partial compliance; the bias toward earlier instructions peaked at 150 to 200 instructions, then faded as failure turned uniform.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: IFScale sections 4 to 5; keyword-inclusion task on 2025 models; the 150-200 budget is the post's reading, not the paper's
- notes/items/arxiv-org-abs-2507-11538.md: the paper itself, sections 4.6 and 4.8: primacy ratio fades toward 1.0-1.5 past 300; omission vs modification split by an 80% prefix match

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post, checked against the IFScale paper
- 2026-11-16 b58: Sources line from the IFScale paper itself; statement unchanged
- 2026-11-17 b122: Sources line from the IFScale repo note
- 2026-11-17 f-b122: verifier b122 (log 16950): IFScale repo Sources line removed; the paper note's line already backs the omission-dominance finding from the same study
