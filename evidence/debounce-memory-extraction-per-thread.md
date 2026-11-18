---
name: Debounce memory extraction until the conversation goes quiet
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Run memory extraction in the background per thread: a new job for a thread cancels the pending one and is scheduled after a delay, so memory forms once the conversation pauses rather than mid-conversation.

## Sources
- sources/repos/langchain-ai__langmem.md: reflection.py; the docs cite redundant work, incomplete context and token use as the reasons; unmeasured

## History
- 2026-11-18 b137: created from the langmem repo study
