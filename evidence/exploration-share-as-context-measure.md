---
name: Use the read-and-search share as a cheap measure of starting context
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Score a change to an agent's starting context also by the share of each run spent reading and searching: good starting context should shrink it without hurting results.

## Sources
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: the note's hypothesis; the post claims documentation shrinks Info but shows no before and after data

## History
- 2026-11-16 b44: created from the each::labs agent-timing post; a cheap cost measure beside the result
