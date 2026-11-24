---
name: A long-lived agent stops when its own instructions are superseded
aliases: []
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: drop-stale-before-exposure, type: borrows_from, why: "retire what is superseded before it acts; here the stale item is the agent's own instructions, not a stored fact"}
---
A long-lived agent checks at each cycle start whether the instructions it runs have been superseded; if a newer version is published, it stops without acting, so it can be relaunched on the current one.

## Implementations
- sources/repos/NVIDIA__OpenShell.md: a long-lived watcher reads the published payload version at each cycle start and, if newer than its own, stops without writing so the operator relaunches it (unmeasured)
- sources/repos/anthropics__claude-agent-sdk-python.md: the system prompt is recorded on a session's first request and reused after resume, so an edited prompt does not reach the running session until compaction or a new session (the case to avoid, unmeasured)
- bound: sources/repos/enes-alatas__spool.md: relaunching (rotating) a running agent on every instruction change was built and rejected as costing more than it buys; a system note carrying the changeable sections whole, overriding the old prompt where they disagree, binds the running session instead (unmeasured)
- bound: sources/repos/NousResearch__hermes-agent.md: auto-loaded skills are resolved once when a session's system prompt is first built and reused for the whole conversation so prompt caching stays intact; config edits reach only the next session (unmeasured)

## History
- 2026-11-17 f-b100: created (verifier b100, log 14444): no idea covered an agent checking that its own instructions are current, so new rather than an instance of drop-stale-before-exposure
- 2026-11-17 b113: refined with the Claude Agent SDK repository; statement unchanged
- 2026-11-17 f-b113: claude-agent-sdk-python line marked the case to avoid (verifier b113, log 15965): a snapshotted prompt reused with no currency check is the failure this pattern guards against; statement unchanged
- 2026-11-17 f-b123: spool bound added (verifier b123, log 17133): relaunch on every instruction change built and rejected; statement unchanged
- 2026-11-17 f-fix-b127: spool bound corrected (verifier fix-b127, log 18020): spool re-sends every changeable section whole on any change, not only the changed sections; statement unchanged
- 2026-11-23 b181: bound line from the Hermes Agent repo study (instructions frozen per session to keep the prompt cache); statement unchanged
