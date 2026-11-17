---
name: A separate step verifier passed a wrong terminal status that the next slice caught
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In one team's agent harness, a separate verifier that reads the diff, command output and ledger after each step passed a webhook with the wrong terminal status; the next slice caught it.

## Sources
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: one admitted failure; anecdote

## History
- 2026-11-16 f-b44: created (verifier b44, log 6373): split from read-only-by-prompt-verifier-wrote; a verifier passing wrong work is the error independent-verifier says to measure
