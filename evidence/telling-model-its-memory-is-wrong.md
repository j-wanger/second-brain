---
name: Telling the model its memory was wrong got docs read; softer wording did not
kind: finding
attached_to:
  - {to: unknown-gaps-need-always-loaded-pointers, as: evidence+}
---
On one eval with six runs, 'Prefer retrieval-led reasoning' got 0%, 'CRITICAL: MUST read docs' about 20-40%, and a line saying what the model remembers about the framework is wrong for this project 6/6.

## Sources
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: Vercel wording follow-up, PR #88997

## History
- 2026-11-16 b62: created, from Vercel's AGENTS.md versus skills post
