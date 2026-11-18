---
name: Loud must-invoke wording made agents skip project files
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Another team reported 56% of skills never invoked, and loud 'MUST invoke' wording made agents anchor on the docs and skip project files.

## Sources
- notes/items/blog-langchain-com-evaluating-skills.md: Vercel's report as cited by the note; second-hand
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: Vercel's post, first-hand: 'MUST invoke' made agents anchor on docs and miss project files; 'explore first, then invoke' did better, no separate numbers

## History
- 2026-11-16 b30: created from LangChain's Evaluating Skills
