---
name: Vary repeated context so the agent does not copy its rhythm
aliases: [few-shot rhythm, do not get few-shotted]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: stable-prefix-for-cache, type: contrasts, why: "variation in templates and phrasing can change the prefix and break caching"}
---
An agent imitates patterns in its own context: a long run of uniform action-observation pairs makes it repeat that rhythm after it stops fitting. Add small controlled variation in templates and phrasing.

## Implementations
- notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: Manus reports agents copying the rhythm of repeated steps, such as reviewing 20 resumes, and adds controlled variation in serialization and phrasing (practitioner rule, unablated)
- bound: notes/items/manus-im-blog-context-engineering-for-ai-agents-lessons-from-building-manus.md: variation conflicts with keeping the prompt prefix stable for caching, so it belongs after the stable part (inferred)
- sources/repos/HKUDS__nanobot.md: nanobot's maintainer notes say anything written into memory, history or prompt inputs is replayed and becomes an example the model imitates, so templates and tool descriptions are reviewed like runtime code (unmeasured)

## History
- 2026-11-16 b61: created from Manus's context-engineering post; no idea covered self-imitation from uniform context
- 2026-11-17 b94: refined with the nanobot repo note; statement unchanged
