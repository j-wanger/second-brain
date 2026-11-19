---
name: Telling the model its memory was wrong got docs read; softer wording did not
kind: finding
attached_to:
  - {to: learned-context-states-facts-not-advice, as: evidence+}
---
On one eval with six runs, 'Prefer retrieval-led reasoning' got 0%, 'CRITICAL: MUST read docs' about 20-40%, and a line saying what the model remembers about the framework is wrong for this project 6/6.

## Sources
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: Vercel wording follow-up, PR #88997

## History
- 2026-11-16 b62: created, from Vercel's AGENTS.md versus skills post
- 2026-11-19 b169: moved from keep-loaded-context-small to learned-context-states-facts-not-advice (consolidation): a line stating a fact about the environment worked 6/6 where behaviour advice lines got 0% and 20-40%
