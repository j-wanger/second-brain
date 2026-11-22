---
name: An extension placed between client and agent can change what the agent sees
aliases: [proxy extensions, extensions in front of the agent]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: context-budget, role: primary}
  - {hub: agent-misuses-its-tools, role: also}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: what reaches the agent as context and tools shapes its behaviour; differs: this one is where an extension sits, that one how a tool's interface is written and tuned"}
---
An extension placed between the client and the agent can change what the agent sees: its context, its tools and the responses it gets. A tool server behind the agent can only answer the calls the agent makes.

## Implementations
- sources/repos/agentclientprotocol__agent-client-protocol.md: proxy-chains RFD argues tool servers sit behind the agent and cannot inject context or filter tools, and proposes proxies chained between client and agent instead (unmeasured)

## History
- 2026-11-17 f-b111: created (verifier b111, log 15745): the b111 store_gap said no idea covers where extensions sit, which PROCESS makes new; the proxy technique moved here from tool-interface-is-context
- 2026-11-22 b176: middleware-rewrites-tools-per-call attached as technique: second independent source notes/items/gh-langchain-ai-deepagents.md (second-source pass)
