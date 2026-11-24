---
id: harness-engineering/11
theme: harness-engineering
question: When to start, keep and release the agent's runtime resources
status: proposed
ideas:
- bound-helper-process-footprint
- provision-sandbox-on-demand
- warm-cache-only-when-it-pays
---
**Default:** Keep the session's state outside the execution sandbox and create the sandbox only when a tool call needs one [[provision-sandbox-on-demand]]. Cap what each helper process the tools start holds, close idle parts, shut them down after inactivity and restart on demand [[bound-helper-process-footprint]]. Refresh an idle session's prompt cache only when the chance of a real request before expiry, times what a cache hit saves, clears a set threshold [[warm-cache-only-when-it-pays]].
**Why:** The agent starts without waiting for a sandbox, and a dead one is rebuilt without losing the session [[provision-sandbox-on-demand]]. Helpers such as language servers keep holding memory and files after the agent moves on [[bound-helper-process-footprint]]. A refresh pays only if a real request arrives before expiry [[warm-cache-only-when-it-pays]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
