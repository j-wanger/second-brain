---
name: Send a reasoning model's earlier reasoning back in its own turn history
aliases: [reasoning dropped from history, multi-turn reasoning replay]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: share-full-traces-between-agents, type: overlaps, why: "shared: later turns depend on earlier reasoning being passed along; differs: this one is one agent's own history and the format its model expects, that one hand-offs between agents"}
---
When a reasoning model works over several turns, send its earlier reasoning back in the history where its format expects it. History stripped of that reasoning can break the model's later tool calls.

## Implementations
- sources/repos/Chuw1__handoff-audit.md: the audit's runs on gpt-oss-20b send its reasoning back between turns after history without it broke later tool calls
- bound: sources/repos/MSR-Orchard__Self-HPO.md: Self-HPO strips reasoning blocks from the assistant history when the trained policy serves as harness proposer through a proxy, the contrary practice; reason and effect not stated, so not shown to fail (unmeasured)
- bound: sources/repos/aisa-group__compaction.md: an optional compaction step keeps reasoning only for the most recent assistant turn by default and drops older reasoning from later prompts, the contrary practice; its effect is not measured, so not shown to fail (unmeasured)
- sources/repos/allenai__sera-cli.md: the proxy re-wraps earlier assistant text in think tags, as in the model's training, when replaying history (unmeasured)

## History
- 2026-11-17 f-b90: created (verifier b90, log 13428): b90's store_gap said no idea covers a single agent's own turn history, and share-full-traces-between-agents is stated for several agents, so the outcome is new; dropped-reasoning-broke-tool-format moved here as evidence+
- 2026-11-17 b98: refined with the Self-HPO repo study; statement unchanged
- 2026-11-17 f-b98: Self-HPO line marked as a contrary practice of unknown effect (verifier b98, log 14267): unmarked, it read as an instance; statement unchanged
- 2026-11-17 b111: refined with the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 b112: refined with the sera-cli repo study; statement unchanged
- 2026-11-17 f-b111: aisa-group compaction line marked as a contrary practice of unknown effect (verifier b111, log 15774): unmarked, it read as an instance, the defect f-b98 fixed for Self-HPO; statement unchanged
