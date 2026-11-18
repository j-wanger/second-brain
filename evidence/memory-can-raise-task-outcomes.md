---
name: "Memory kept across sessions can raise task outcomes, credited to the whole system"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Memory an agent keeps across sessions can raise its task outcomes, not only its recall. Without an ablation, credit a gain to the memory system as a whole, not to any one of its rules.

## Sources
- notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md: a vendor reports merge rate and review approval rising with cited, voted, expiring memory; no arm isolates expiry, voting or citation checks
- notes/items/gh-thedotmack-claude-mem.md: an observer model compresses each session's tool calls into typed records injected at the next session start; no eval checks that later work improves (unmeasured)
- notes/items/liao-gg-blog-agents-dont-need-memory.md: the author argues memory benchmarks of conversational recall test trivia, and the right test is a long-horizon software task benchmark (unmeasured)

## History
- 2026-11-18 c: demoted from idea memory-can-raise-task-outcomes: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
