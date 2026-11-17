---
merged_into: camel-utility-cost
name: A provenance-gated injection defense cost about 7 points of task success
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
A defense that fixes the plan before reading data and gates tool calls on argument provenance solved 77% of AgentDojo tasks with its guarantee, against 84% undefended.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL, figures from the paper abstract; the README warns the interpreter likely has bugs and is unmaintained

## History
- 2026-11-17 b72: created from CaMeL
- 2026-11-17 m-b71: merged into camel-utility-cost (b71, the same CaMeL AgentDojo result of 77% with the guarantee vs 84% undefended)
