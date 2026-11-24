---
name: An agent serving several people reads with the asker's access
aliases: [per-requester access, bot-wide credential leak]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: delegation-never-raises-authority, type: overlaps, why: "shared: whoever acts for someone must not exceed that party's authority; differs: there the delegator is an agent at a handoff, here a person asking a shared agent whose store and search hold everyone's records"}
---
An agent that serves several people should read stores and search on behalf of the person asking, with that person's access. With one agent-wide credential, its memory and search return, and can repeat, one person's private records to another.

## Implementations
- sources/repos/garrytan__g-harness-evals.md: a multi-member eval reports leaks (a direct-message fact in another member's conversation) and cross-scope reads, including those made through the memory store, beside pass
- sources/repos/nanocoai__nanoclaw.md: the isolation guide says channels that share an agent share its memory, so different people need separate agents or information crosses between them (unmeasured)
- sources/repos/open-inspect__background-agents.md: bot-triggered review and mention sessions, and autofix turns that are not the owner's prompt, cannot read or save the owner's personal memories; the control plane decides from the calling service (unmeasured)
- sources/repos/openclaw__openclaw.md: the agent's gateway tool calls carried implicit admin scopes, letting a non-owner messaging it escalate; dropped for least-privilege scopes per method and owner-only tools enforced centrally (unmeasured; the case to avoid)

## History
- 2026-11-17 b126: created from the g-harness-evals repo study; no idea bound an agent's reads to the requester's own access
- 2026-11-18 b146: refined with the Open-Inspect repo study; statement unchanged
- 2026-11-18 m-b143: merge repair: b143 and b146 lanes both appended to this file, leaving the Open-Inspect line below a second History heading; line copied into ## Implementations (the History copies stay, since History is append-only); statement unchanged
- 2026-11-18 b143: refined with the nanoclaw repo study; statement unchanged
- 2026-11-18 f-m-b143: removed the union-merge copies (a stray Open-Inspect bullet in History, a second History heading, a duplicated b126 entry), which no lane wrote as history (verifier m-b143, log 19717); the b143 entry, which sat under the removed first heading, is carried above, after the entries already under the kept heading; statement unchanged
- 2026-11-23 b178: refined with OpenClaw's dropped implicit admin scopes (removal lens, the case to avoid); statement unchanged
