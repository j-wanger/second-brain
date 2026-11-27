---
name: An extension that changes what the agent sees needs admission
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
An extension between client and agent can change what the agent sees: its context, tools and results. Admit it under the same authority checks, and preserve the relevant source, status and failure information it handles.

## Implementations
- sources/repos/agentclientprotocol__agent-client-protocol.md: proxy-chains RFD argues tool servers sit behind the agent and cannot inject context or filter tools, and proposes proxies chained between client and agent instead (unmeasured)

## History
- 2026-11-17 f-b111: created (verifier b111, log 15745): the b111 store_gap said no idea covers where extensions sit, which PROCESS makes new; the proxy technique moved here from tool-interface-is-context
- 2026-11-22 b176: middleware-rewrites-tools-per-call attached as technique: second independent source notes/items/gh-langchain-ai-deepagents.md (second-source pass)
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/5 (sources/owner/2026-11-26-walkthrough-harness-engineering-5-tool-choices.md); reviewer-accepted wording (review/harness-engineering-5-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
