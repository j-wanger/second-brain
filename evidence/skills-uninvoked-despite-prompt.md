---
name: Skills went uninvoked; a prompt to use them reached only 70%
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
Library skills lifted task completion from 9% to 82%, yet on one task the agent never invoked the relevant skill, and a prompt telling it to use skills raised invocation only to 70%.

## Sources
- notes/items/blog-langchain-com-evaluating-skills.md: the post gives no task count, run count or spread

## History
- 2026-11-16 b30: created from LangChain's Evaluating Skills
- 2026-11-19 b169: moved from keep-loaded-context-small to separate-retrieval-from-use (consolidation): the relevant skill was never invoked: a never-read failure
- 2026-11-19 f-b169: verifier b169 (log 22765): restored to keep-loaded-context-small (evidence-), kept on separate-retrieval-from-use: an on-request skill not fetched is the absorbed fetch-condition failure
