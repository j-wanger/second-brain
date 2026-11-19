---
name: Write text an agent must act on in a controlled language
aliases: [controlled language for agents, simplified technical English for prompts, one word one meaning]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: tool descriptions and error text are read by the agent and must be written for it; differs: this one sets a wording discipline for any text an agent parses alone, including instructions and requirements"}
---
Text an agent or downstream system must parse with no human to resolve ambiguity, such as tool descriptions, error messages, inter-agent instructions and requirements, should follow a controlled language: one instruction per sentence, one word per meaning.

## Implementations
- sources/repos/strictdoc-project__strictdoc.md: a vendored ASD-STE100 skill applies its strict mode to procedures, error messages, tool descriptions and inter-agent instructions, wherever a wrong reading has a cost (unmeasured)
- sources/repos/strictdoc-project__strictdoc.md: requirements at the lowest level are written to be implementable by developers and AI agents without further information, in EARS sentence templates said to reduce ambiguity for both (unmeasured)
- sources/repos/yamadashy__repomix.md: vocab notes fix one canonical name per concept when several agents invent different names for the same module (unmeasured)

## History
- 2026-11-18 b158: created from the StrictDoc repo study; tool-interface-is-context covers designing tool text for the agent, not a wording discipline for all agent-read text
- 2026-11-18 b164: refined with the Repomix repo study; statement unchanged
