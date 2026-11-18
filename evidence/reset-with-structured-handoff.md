---
name: Reset to a fresh agent with a structured handoff instead of compacting
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
  - {to: reset-context-to-break-fixation, as: technique}
---
Instead of compacting in place, end the session and start a fresh agent from a structured handoff of the work so far.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: needed for one model whose early wrap-up compaction did not cure; dropped one model version later
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: a harness has the agent write a short note about every 90 minutes, clears context, and keeps the environment
- notes/items/gh-caoshiyi-eat.md: EAT swaps a persistent supervisor session for a fresh one after an expensive turn, with a handover note to read the last three iterations from disk
- notes/items/gh-parcadei-continuous-claude.md: sessions end often instead of compacting: state is saved to files, the context cleared, and the session restarted with that state reloaded (unmeasured)
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: an HN comment: a fresh session with a handoff document beats long context (unmeasured)
- sources/repos/enes-alatas__spool.md: rotation well before the context wall, with a self-written handoff note (rationale asserted)
- sources/repos/gastownhall__gastown.md: a PreCompact hook cycles the worker to a fresh session with a handoff, and the successor picks up its assigned work through the SessionStart hook (unmeasured)
- sources/repos/parcadei__Continuous-Claude-v3.md: README mantra 'compound, don't compact': extract learnings automatically, then start fresh with full context (unmeasured)
- sources/repos/rsi-gear__gear.md: a fresh session per handoff records each handoff explicitly; the spec notes the saving comes from loading only what recovery needs, at the cost of session rebinding and prompt-cache loss
- sources/repos/thedotmack__claude-mem.md: plugin/skills/handoff/SKILL.md; the handoff ranks what was tried and why it failed as its most important section, beside goal, theory and next steps (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
- 2026-11-16 b53: attached to reset-context-to-break-fixation; Sources line from Breunig's post (periodic reset with a note)
- 2026-11-16 b53: Sources line from Breunig's post
- 2026-11-16 b53: Sources line from EAT
- 2026-11-16 b60: Sources line from Continuous Claude; statement unchanged
- 2026-11-17 b73: Sources line from the "why are coding agents so dumb" post
- 2026-11-17 b123: Sources line from the spool repo study
- 2026-11-17 b127: Sources line from the Gas Town repo study; statement unchanged
- 2026-11-18 b148: Sources line from the Continuous-Claude-v3 repo study
- 2026-11-18 b153: Sources line from the Gear repo study; statement unchanged
- 2026-11-18 f-b148: verifier b148 (log 19822): the item already cites the Continuous Claude note for ending sessions and reloading state instead of compacting; parcadei__Continuous-Claude-v3 line removed; statement unchanged
- 2026-11-18 b159: Sources line from the claude-mem repo study; statement unchanged
