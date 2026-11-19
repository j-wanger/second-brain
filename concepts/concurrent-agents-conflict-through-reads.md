---
name: Agents sharing live state conflict through what they read, not only what they write
aliases: [agent concurrency control, serializability for agents, read-side conflicts]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: agents working at once leave a combined result no one checked; differs: this one is live shared state and read dependencies, which a textual merge cannot catch"}
  - {to: single-writer-agents, type: overlaps, why: "shared: concurrent writers break each other's assumptions; differs: this one keeps several writers and orders them, and an agent that only reads needs no coordination"}
---
Agents acting at once on one live shared system can each succeed yet leave a state no serial order would produce, because one acted on what it read before another's write. Disjoint write sets and fork-and-merge catch only textual conflicts.

## Implementations
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent's example: a repair agent lists deployments before a canary exists while a canary agent copies the bad image; both report success and the canary ships the bad image
- notes/items/arxiv-org-abs-2606-15376.md: an agent that never writes the shared target needs no concurrency control, so a read-only grader or tool builder can run beside writers freely (unmeasured)
- sources/repos/Dicklesworthstone__claude_code_agent_farm.md: parallel agents claim random chunks of one shared problem list by prepending a done mark to lines, with no lock, so two can claim the same lines (inferred, unmeasured)
- sources/repos/nirecom__agents.md: subagent dispatch is parallel by default, serial dispatch must state its dependency, and a target that may be shared is treated as dependent (unmeasured)
- sources/repos/omnara-ai__omnara.md: shared memory files keep each agent's last-seen digest and reject a write from an agent that never read the file or read it before its last change, telling it to read again (unmeasured)

## History
- 2026-11-17 b75: created from CoAgent; no idea covered read-side conflicts between agents on live shared state
- 2026-11-17 b91: Implementations line from claude_code_agent_farm
- 2026-11-17 b110: parallel-proposals-one-snapshot-one-reducer (technique) attached from the ACE repo study; statement unchanged
- 2026-11-17 b111: refined with the Agent of Empires repo study; statement unchanged
- 2026-11-17 f-b111: agent-of-empires line removed (verifier b111, log 15739): private per-session stores avoid shared live state, so they are not an instance of conflicts through reads on shared state; statement unchanged
- 2026-11-18 b144: refined with the nirecom/agents repo; statement unchanged
- 2026-11-18 b145: refined with the Omnara repo study; statement unchanged
- 2026-11-18 c: recheck-staleness-under-the-claim demoted to technique recheck-staleness-under-the-claim, attached here ('Re-make the judgment under the claim that acts' is a generic lock mechanism from one test runner's issue, a specific guard against acting 'on what it read before another's write'.)
