---
name: Shuffled haystacks beat logically ordered ones
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
In synthetic needle-in-a-haystack tests across 18 models, every model did better when the surrounding haystack was shuffled than when it was logically ordered.

## Sources
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: Chroma context-rot report; synthetic haystacks, untested on real context; the note calls it surprising
- notes/items/gh-chroma-core-context-rot.md: the repo README restates the shuffled-over-coherent result and that distractors hurt more as length grows; not verified by the note

## History
- 2026-11-16 b58: created from Anthropic's context engineering post
- 2026-11-17 b81: Sources line from Chroma's context-rot repo; statement unchanged
