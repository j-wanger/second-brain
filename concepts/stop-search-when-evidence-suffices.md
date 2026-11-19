---
name: Tell the agent when to stop searching
aliases: [retrieval budget, search stopping rule]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: keep-loaded-context-small, type: supports, why: "a stopping rule keeps searches made only to polish an answer from filling the context"}
---
Give an agent a stopping rule for search: name when another search is justified, such as a missing required fact, and rule out searches made only to polish wording, add examples or cite nonessential detail.

## Implementations
- sources/repos/openai__skills.md: a vendor prompting guide calls retrieval budgets stopping rules for search, telling the model when enough evidence is enough (unmeasured)
- sources/repos/rsi-gear__gear.md: a source-discovery procedure moves to another store after a narrow and a broader query add nothing, and never treats endpoint search as proof of absence (unmeasured)

## History
- 2026-11-18 b147: created from the OpenAI skills catalog repo study; no idea covered when an agent should stop searching
- 2026-11-18 b153: Implementations line from the Gear repo study; statement unchanged
