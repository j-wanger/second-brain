---
name: Loud must-invoke wording made agents skip project files
kind: finding
attached_to:
  - {to: instruction-fights-the-weights, as: evidence+}
---
Another team reported 56% of skills never invoked, and loud 'MUST invoke' wording made agents anchor on the docs and skip project files.

## Sources
- notes/items/blog-langchain-com-evaluating-skills.md: Vercel's report as cited by the note; second-hand
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: Vercel's post, first-hand: 'MUST invoke' made agents anchor on docs and miss project files; 'explore first, then invoke' did better, no separate numbers

## History
- 2026-11-16 b30: created from LangChain's Evaluating Skills
- 2026-11-19 b169: moved from keep-loaded-context-small to instruction-fights-the-weights (consolidation): loud MUST wording backfired, making agents anchor on docs and skip project files: the shouted-prompt signal, not a standing-size result
