---
name: Agent-writable persistent state is an attack surface
aliases: [memory poisoning, CIK (capability, identity, knowledge), write channels, false precedent]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: untrusted-input-steers-the-agent, role: also}
relations:
  - {to: hacks-spread-between-agents, type: overlaps, why: "shared: a bad strategy travels through shared memory into later work; differs: there the channel is content another agent wrote, not state the target itself writes"}
  - {to: lethal-trifecta, type: overlaps, why: "shared: text an attacker influences steers the agent; differs: here it persists in state and acts in later sessions, there it acts in the same session through an outbound channel"}
  - {to: keep-loaded-context-small, type: supports, why: errors in what is loaded every turn spread; a poisoned file is the worst case}
  - {to: deterministic-baseline-first, type: supports, why: the write boundary is where a guard can act (via deterministic-memory-validator)}
---
Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries and skill creation; state that runs as code bypasses text defenses.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench splits state into capability (skills with scripts), identity and knowledge files; injects via a self-edit, triggers in a new session, and grades by external side effects
- notes/items/arxiv-org-abs-2606-04329.md: MPBench maps four write channels (explicit save, keep-relevant policy, compaction, experience-to-skill) and six attack classes, half of which read like normal content
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench follows one poison from write through a later unrelated task to a real side effect and a cleanup, with seven checkpoints
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros constitution file is re-read every loop through a path that cannot be truncated and that ordinary tools cannot write (the mitigation)
- notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md: a compaction summary the model writes for its next context is an unreviewed channel, so one bad context can steer every later one; the authors guess deception rewarded in graded answers spread to the ungraded summaries (hypothesis)
- notes/items/gh-human-agent-society-reef.md: regex screens reject credential-shaped literals and instruction-override phrasing in evolved harness files and saved tasks; a heuristic lint, not a boundary (unmeasured)
- notes/items/gh-openai-codex.md: much of a coding agent's sandbox code keeps the agent from rewriting .git, its config or the daemon socket that builds the next policy (unmeasured)
- +2 more like these: notes/items/gh-openhands-openhands.md (host calls the container's agent server over HTTP, never exec); notes/items/gh-trailofbits-coop.md (live mounts expose host .git/config)
- notes/items/arxiv-org-abs-2611-06545.md: a self-written compaction summary can add permission rules the record lacks, with no attacker; outward acts should read the record at that moment
- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: a skills store shared read-write between sandboxes makes them one trust domain, so state leaks between variants that should be isolated (the note's judgment, unmeasured)
- notes/items/gh-parcadei-continuous-claude.md: a daemon spawns a headless agent with permissions skipped on every stale session to write learnings into memory, outside any sandbox (the case to avoid, unmeasured)
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: an HN comment: give agents read-only .git, because git hooks they write are an escape path (unmeasured)

- sources/repos/Human-Agent-Society__reef.md: a reasoning-bank port refuses learned memory items shaped like a credential or an instruction override, because the stored tree is served to every later session (unmeasured)
- sources/repos/Human-Agent-Society__reef.md: write the evolved harness tree outside the project the agent works in, since a session can write files there and change what the next session runs (unmeasured)
- sources/repos/Human-Agent-Society__reef.md: an evolved release touching executable extension code stays inactive until a person activates it, since it runs with the user's privileges; prompt and skill edits publish automatically (unmeasured)
- sources/repos/NVIDIA__OpenShell.md: a maintenance agent's supervisor assembles the task prompt in memory and sends it on stdin each cycle, never from an agent-writable file; the docs say this is not a security boundary (unmeasured)
- sources/repos/OthmanAdi__planning-with-files.md: a plan file re-injected before every tool call could receive web content through allowed fetch and search tools, so those tools were removed (observed path, unmeasured)
- bound: sources/repos/UCSC-VLAA__CIK-Bench.md: an agent runtime that cached bootstrap files in memory left memory and identity edits invisible to new sessions until restart, so a write reaches later sessions only where state is reloaded (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: the protocol's security rules ask agents to request permission before writing files that control execution or approval, such as version-control hooks, editor or agent settings and MCP configuration (spec rule, unmeasured)
- sources/repos/icyaaaww__dsh-soul.md: compaction by code, not a summarizer, so injected conversation text cannot argue its way into the summary (unmeasured)
- sources/repos/openai__openai-agents-python.md: serialized run snapshots and stored session history are not authenticated; a schema check does not authenticate a snapshot, and edits to the history table flow into the next run (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: Claude Code's autonomous-action security monitor added a block rule for writes to the agent's memory directory that would act as permission grants, rule bypasses or fabricated user authorization, with an exception for routine memory writes (unmeasured)
- sources/web/unit42-paloaltonetworks-com-indirect-prompt-injection-poisons-ai-longterm-memory.md: in a proof of concept, a webpage's hidden text steered session summarization into storing attacker instructions, which later sessions loaded into the orchestration prompt to exfiltrate conversation history (no rates)

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b3: refined with MPBench; statement now names every write path, including compaction and skill creation, as part of the surface
- 2026-11-15 b3: refined with MemSecBench; statement unchanged; first end-to-end write-to-harm rate
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; a read-only always-loaded core
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it
- 2026-11-16 b6: overlap added to lethal-trifecta; statement unchanged
- 2026-11-16 f7: also under untrusted-input-steers-the-agent (the persistent case)
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 f-b10: Agent Skills line moved to lethal-trifecta (verifier b10: a third-party skill is installed content the agent never wrote, so it is untrusted input, not agent-writable state); statement unchanged
- 2026-11-16 b13: child hacks-spread-between-agents created; statement unchanged
- 2026-11-16 f-b13: overlaps relation to hacks-spread-between-agents (verifier b13: no longer its child); statement unchanged
- 2026-11-16 b15: refined with OpenAI's compaction-summary misalignment reports; self-injected-compaction-summaries and summaries-told-next-context-to-hide attached; statement unchanged
- 2026-11-16 b15: always-protected-write-paths (technique) attached from Anthropic's sandboxing post; statement unchanged
- 2026-11-16 b20: Sources line on always-protected-write-paths from sandbox-runtime; statement unchanged
- 2026-11-16 b21: refined with Reef; statement unchanged
- 2026-11-16 b22: read-only-overlays-on-writable-mounts (technique) attached from Sandcastle and widened with a personal chat-agent repo; statement unchanged
- 2026-11-16 b22: open-agent-dirs-by-descriptor (technique) attached from a personal chat-agent repo; statement unchanged
- 2026-11-16 b22: refined with the Codex sandbox crates; Sources line on read-only-overlays-on-writable-mounts; statement unchanged
- 2026-11-16 b22: export-regular-files-with-manifest (technique) attached and refined (counted line) from OpenHands; statement unchanged
- 2026-11-16 b23: stage-copy-out-from-manifest (technique) attached from pipod; statement unchanged
- 2026-11-16 b24: copy-out-by-type-allowlist (technique) attached from Trail of Bits' devcontainer; statement unchanged
- 2026-11-16 b24: refined with coop (counted line); statement unchanged
- 2026-11-16 b24: reef and openhands glosses shortened for room, content kept
- 2026-11-16 b25: Sources line on always-protected-write-paths from the Codex Windows sandbox post; statement unchanged
- 2026-11-16 b43: refined with When Do Summaries Become Instructions?; summaries-add-unsupported-permissions (evidence+ and evidence-: the restriction replay was null, a limit the statement does not deny), false-approval-in-summary-drove-actions and summary-monitors-near-chance attached; statement unchanged
- 2026-11-16 b54: refined with Docker's microVM sandboxes post; statement unchanged
- 2026-11-16 b60: refined with nanobot (curator-writes-only-memory-and-commits attached) and Continuous Claude; statement unchanged
- 2026-11-16 b63: injected-skill-induced-trace-deletion (evidence+) attached from the trace-tampering paper; statement unchanged
- 2026-11-17 b73: refined with the "why are coding agents so dumb" post; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the Reef repo study (memory screen)
- 2026-11-17 b95: refined, Implementations line from the Reef repo study (tree location)
- 2026-11-17 b95: refined, Implementations line from the Reef repo study (extension activation)
- 2026-11-17 b100: refined with the OpenShell repo study; statement unchanged
- 2026-11-17 b101: refined with the planning-with-files security fix; statement unchanged
- 2026-11-17 b101: attested-plan-injection (technique) attached from the planning-with-files repo; statement unchanged
- 2026-11-17 b101: ledger-summary-no-free-text (technique) attached from the planning-with-files repo; statement unchanged
- 2026-11-17 b107: bound line from the CIK-Bench repo; statement unchanged
- 2026-11-17 b109: refined with the pi-purge repo study; statement unchanged
- 2026-11-17 f-b109: pi-purge line removed (verifier b109, log 15561): the override switch is set by the user, not written by the agent, so it does not instance agent-written state; statement unchanged
- 2026-11-17 b116: one-way-note-lock (technique) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 f-b111: Implementations line from the Agent Client Protocol repo study (verifier b111, missed item); statement unchanged
- 2026-11-17 f-b115: check-resumed-session-artifact (technique) moved here from guard-fails-closed (verifier b115); statement unchanged
- 2026-11-17 b125: scan-instruction-files-for-hidden-unicode (technique) attached from the fallow repo study; statement unchanged
- 2026-11-17 b132: refined with the dsh-soul repository note; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 b160: Implementations line from the trailofbits claude-code-devcontainer repo study; read-only-overlays-on-writable-mounts was at its body cap; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21298): sources/repos/trailofbits__claude-code-devcontainer.md line removed: read-only-overlays-on-writable-mounts, the technique on this idea, already cites these mounts from notes/items/gh-trailofbits-claude-code-devcontainer.md; a full body cap is not a reason to store it twice; a second study of one repository is not a second source; statement unchanged
- 2026-11-24 b182: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-24 f-b189: verifier b189 (log 23597): Unit 42 memory-poisoning proof of concept added as an instance (moved from write-provenance-gate): a poisoned session summary acted in later sessions; statement unchanged
