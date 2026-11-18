---
name: Design so untrusted input cannot trigger consequential actions
aliases: [prompt injection design patterns, dual LLM, plan-then-execute, CaMeL]
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Once untrusted input is read, it must not trigger consequential actions: fix tool calls before reading it, let a privileged model never see it, have sub-agents return only narrow results such as yes/no, or track taint in generated code.

## Sources
- notes/items/simonwillison-net-2025-jun-16-the-lethal-trifecta.md: design-patterns paper (arXiv:2506.08837): action-selector, plan-then-execute, LLM map-reduce, dual LLM, code-then-execute, context-minimization; it accepts general agents are unlikely to get reliable guarantees
- notes/items/arxiv-org-abs-2506-08837.md: the paper itself, Section 3.1: plan-then-execute, LLM map-reduce with boolean or number outputs, dual LLM with a code orchestrator passing symbols, code-then-execute; no measured numbers
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL: the privileged model sees only the query and tool signatures; a tool-less quarantined model fills a schema the planner chose and raises an error when it lacks information
- +1 more like these: notes/items/arxiv-org-abs-2503-18813.md (CaMeL's privileged model writes the plan as code before any tool output; a tool-less quarantined model parses untrusted text into a schema; values carry capabilities, and strict mode taints branches on untrusted data)

## History
- 2026-11-16 b6: created from Willison's lethal trifecta post
- 2026-11-16 b55: Sources line from the design-patterns paper itself; also attached as technique to untrusted-input-cannot-choose-actions
- 2026-11-17 b71: Sources line from CaMeL
- 2026-11-17 b72: Sources line from CaMeL
- 2026-11-17 f-m-b71: verifier m-b71 (logs 11517, 11518): b72's CaMeL repo line and b71's CaMeL paper line restored verbatim; the paper line kept as an uncounted '+1 more' line so the body fits without loss; statement unchanged
- 2026-11-17 b83: Sources line added from Meta's Agents Rule of Two
- 2026-11-17 f-b83: Meta Sources line removed (verifier b83, log 12711): its worked cases remove a leg of the trifecta rather than stop untrusted input already read from triggering actions; moved to lethal-trifecta as an Implementations line
- 2026-11-17 b129: Sources line from the CaMeL repo study; statement unchanged
- 2026-11-17 f-b129: duplicate google-research__camel-prompt-injection line removed (verifier b129, log 17855): a second study of one repository is not a second source; the gh-google-research-camel-prompt-injection line already cites the same privileged/quarantined split from this repository
