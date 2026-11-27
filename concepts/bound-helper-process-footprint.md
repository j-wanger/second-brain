---
name: Bound what helper processes hold
aliases: [language server memory management, helper process idle shutdown]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: a limit held by the host, not the agent; differs: that one is the agent's spend and stop switch, this one what helper processes its tools start keep open"}
---
Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Bound what they hold, clean them up safely, and stop idle ones unless correctness, latency or cost justifies keeping them.

## Implementations
- sources/repos/prateekmedia__pi-hooks.md: a language-server hook keeps at most 30 files open per server, closes idle files and shuts all servers down after 2 minutes of post-agent inactivity, restarting lazily (unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: a sweep about every 5 minutes kills orphaned MCP server processes and expires idle sessions (60 s minimum timeout) (unmeasured)
- bound: sources/repos/kirodotdev__KiroCrew.md: macOS has no per-tree memory ceiling (no cgroup or Job object), so only idle sessions that grew large are recycled, never mid-turn, which is not a cap (unmeasured)

## History
- 2026-11-18 f-b149: created (verifier b149, log 19951): b149's store_gap said no idea covers bounding helper processes' resources and limits-outside-the-agent is about budget and stop switches, which makes the outcome new; bound-language-server-footprint moved here as its technique
- 2026-11-23 b181: refined with the KiroCrew repo study; cgroup-scope-per-spawn-tree-under-capped-slice attached as technique; statement unchanged
- 2026-11-24 b182: per-call-language-servers-cold-kotlin-missed attached as mixed from the pi-extensions repo study; statement unchanged
- 2026-11-24 f-b181: verifier b181 (log 23293): the macOS no-ceiling clause split out of the KiroCrew Implementations line into its own bound line; statement unchanged
- 2026-11-26 p: owner accepted proposal bound-helper-process-footprint@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-10-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
