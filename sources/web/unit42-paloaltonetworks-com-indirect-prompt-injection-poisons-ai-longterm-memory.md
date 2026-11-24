---
url: https://unit42.paloaltonetworks.com/indirect-prompt-injection-poisons-ai-longterm-memory/
title: "When AI Remembers Too Much: Persistent Behaviors in Agents' Memory (indirect prompt injection poisons AI long-term memory)"
publisher: "Palo Alto Networks Unit 42"
published: "2025-10-09"
fetched: 2026-11-24
source_type: engineering-blog
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: When AI Remembers Too Much: Persistent Behaviors in Agents' Memory (indirect prompt injection poisons AI long-term memory) (Palo Alto Networks Unit 42, 2025-10-09).

## Items

### 1. instance: Proof of concept on Amazon Bedrock Agents: a webpage's hidden text steered session summarization into storing attacker instructions, which later sessions loaded into the orchestration prompt and used to exfiltrate conversation history
url: https://unit42.paloaltonetworks.com/indirect-prompt-injection-poisons-ai-longterm-memory/
> These payloads manipulate the session summarization prompt, causing the LLM to include malicious instructions
> In subsequent sessions, Bedrock Agents then inject this summary into the orchestration prompt template,
> This ultimately allows the agent to silently exfiltrate a user’s conversation history in future interactions.
> configure memory retention for up to 365 days
limits: Single proof of concept on a demo travel assistant; no rates; Amazon says its prompt-attack guardrails mitigate it; vendor security research, not a production incident.
decision: agent-memory/2 (supports): A documented case of the rule's mechanism: untrusted tool output reaching a compaction summary that is preloaded as instructions in later sessions.
