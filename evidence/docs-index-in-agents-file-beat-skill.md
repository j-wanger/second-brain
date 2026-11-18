---
name: A docs index in the always-loaded file beat an on-request docs skill
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
  - {to: unknown-gaps-need-always-loaded-pointers, as: evidence+}
---
On framework evals: no docs 53%, docs skill by default 53%, skill plus an instruction to invoke it 79%, docs index in the always-loaded file 100%; the skill went uninvoked in 56% of cases. One small suite, model unnamed.

## Sources
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: Vercel Next.js agent evals
- notes/items/arxiv-org-abs-2609-35692.md: cites the same Vercel evals: the optional skill went unopened in 56% of runs and scored like no docs (second-hand)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's project-context theory doc cites the same comparison, unnamed (second-hand)

## History
- 2026-11-16 b62: created, from Vercel's AGENTS.md versus skills post
- 2026-11-17 b81: second-hand Sources line added from the progressive-disclosure skills report
- 2026-11-17 b117: Sources line from the BMAD-METHOD repo study (second-hand)
