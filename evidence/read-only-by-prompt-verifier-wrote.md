---
name: A verifier told to be read-only edited a test
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
In one team's agent harness, a verifier read-only by instruction edited a test file once, and a verifier passed a webhook with the wrong terminal status; the team found only boundaries in code and the write path held.

## Sources
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: anecdotes; the note's reading: a read-only tester must be read-only by mount, not by prompt

## History
- 2026-11-16 b44: created from the each::labs agent-timing post; restraint given as text failed; restraint held by the write path did not
