---
name: Save working state before context is lost
aliases: [write state to disk before eviction]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: capture-now-organize-later, type: contrasts, why: forces capture at a fixed point rather than deferring it}
  - {to: knowledge-moves-between-layers, type: supports, why: the saved state is the layer that survives eviction}
  - {to: learn-the-context-policy, type: overlaps, why: "shared: deciding what survives when context must shrink; differs: there the model edits the live context under a learned policy"}
---
Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.

## Implementations
- bound: notes/items/arxiv-org-abs-2606-04329.md: MPBench: compaction summaries written to memory carry untrusted text unfiltered, and an attacker can push the compaction trigger
- notes/items/code-claude-com-docs-en-scheduled-tasks.md: a resume drops background tasks and their exit notices can be lost, so a recurring check reconciles state from durable records rather than waiting for notifications (unmeasured)
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: a fine-tuned compression model condenses history into key details, events and decisions; the vendor calls it hard (unmeasured)
- notes/items/gh-pydantic-pydantic-ai.md: durable execution serializes run context across activity boundaries, and a compat test pins operation names so a rename cannot orphan in-flight runs (unmeasured)
- notes/items/earendil-com-posts-compaction-in-pi.md: compaction keeps about 20,000 recent tokens verbatim, never cuts on a tool result, and appends a structured summary (goal, constraints, progress, decisions, next steps) plus read and modified file lists extracted from tool calls by code
- notes/items/earendil-com-posts-compaction-in-pi.md: the system prompt is re-sent whole, so an instruction placed there survives every compaction, while one in the first user message is paraphrased into the summary (inferred from the cut rule)
- notes/items/gh-qin-sor-agent-context-lab.md: re-injecting constraints after compaction keeps them by construction (unmeasured)
- +5 more like these: notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/gh-gastownhall-gastown.md (external tracker); notes/items/anthropic-com-engineering-building-c-compiler.md (fresh session per loop); notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md (auto-compaction fires near the window limit; self-written constraints land in its summary, unmeasured); notes/items/gh-ark0n-codeman.md (clear-and-continue cycles lose agreements; avoid, inferred)
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: the lead saves its plan to external memory because context truncates past 200k tokens; finished phases are summarized into memory before fresh subagents take over (unmeasured)
- +1 more from lanes b39-b42 (listed without their own line): notes/items/arxiv-org-abs-2608-11242.md (goal-shaped summaries drop side rules)
- notes/items/code-claude-com-docs-en-hooks.md: after compaction, instruction files, rules, memory, skill descriptions and the plan reload from disk, but context hooks added earlier is only summarized
- notes/items/gh-anthropics-claude-code-issues-89733.md: the harness re-injects the project rule file, unscoped rules and auto memory from disk after compaction, while context hooks added earlier is summarized away
- notes/items/gh-mariomagdy-foreman.md: built because the orchestrator forgot its run after compaction and finished jobs sat unseen for hours (unmeasured)
- notes/items/news-ycombinator-com-item-id-50366117.md: instructions to a model are 'squishy' and forgotten after compaction, so work lives in external cards pushed to the agent (one self-report)
- notes/items/code-claude-com-docs-en-hooks.md: a pre-compact hook's output (up to 10,000 chars) steers the compaction summary, and a compact-matched session-start hook adds its output to the compacted context (documented, unmeasured)
- notes/items/arxiv-org-abs-2603-17104.md: ProjectGuard keeps durable design commitments in an external store outside the context and briefs the agent before each turn across a long session with compaction
- notes/items/gh-obra-superpowers.md: a per-plan progress ledger file survives compaction, against controllers re-running completed tasks (unmeasured)
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: structured note-taking: the agent writes a to-do list or NOTES.md outside the window and reads it back after a reset (unmeasured)
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files keeps plan, findings and progress in files that hooks re-inject at turn start, before tools and after compaction, so the agent need not decide to read them
- notes/items/arxiv-org-abs-2610-31778.md: benchmarks hide compaction damage because the goal is fixed and progress is saved to disk; rules that live only in the conversation do not survive
- notes/items/arxiv-org-abs-2610-31778.md: keep rules a long session must obey in files that are re-read, not in conversation turns, and enforce critical rules by isolation rather than instruction (the note's inference)
- notes/items/arxiv-org-abs-2606-22528.md: an agreement spoken only in chat sits in the channel compaction erases most; write the decision into a re-injected file when made, and move a practice that still fails into the acting tool (inferred)
- notes/items/gh-temporalio-sdk-python.md: Temporal's agent-framework integrations wrap model calls as activities, so a crashed agent run resumes from recorded results (unmeasured)
- bound: notes/items/gh-vercel-labs-durable-harness.md: for short single-shot runs graded afterwards, rerunning a crashed run from scratch is cheaper, and a resumed run is not the same treatment as a clean one (the note's judgement)
- notes/items/gh-gastownhall-beads.md: Beads injects the work list and memories at session start and again from a pre-compaction hook (unmeasured)
- notes/items/gh-trailofbits-claude-code-config.md: path-scoped rules are not re-injected after compaction, only on the next matching file read, so event-loaded context is lost until the event recurs (the case to avoid)
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: a client-side memory tool has the agent write what it learns to files and read them back on demand, with a forced 'assume interruption' prompt so progress survives context resets (unmeasured)
- notes/items/arxiv-org-abs-2604-03515.md: mini-swe-agent has no compaction and crashes on context overflow (the case to avoid)
- sources/repos/Agile-V__agentic_agile_v.md: Agile-V's session-end hook writes a handoff file listing changed files and next steps for the next session or reviewer (unmeasured)
- sources/repos/Agile-V__agile_v_skills.md: Agile V's human-gate pause appends a checkpoint row with a resume token before ending the turn and resumes only from file state with a matching token (unmeasured)
- sources/repos/Ark0N__Codeman.md: the respawn cycle has the agent write a progress summary to CLAUDE.md before /clear and /init re-read it, and skips cycles during a usage-limit pause so /clear cannot wipe it (unmeasured)
- sources/repos/Ark0N__Codeman.md: the controller, not the agent, keeps the user's last 50 prompts and stated goals per owner and directory, so they survive /clear and respawns (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: a multi-hundred-turn session re-reads its durable roadmap files each turn and trusts them over possibly compacted memory, doing one coherent unit per turn (unmeasured)

- sources/repos/ImprintLab__git-context-controller.md: the skill suggests a checkpoint commit after each coherent unit of work, and alternatives explored in worktrees merge back with a synthesis note of learnings (unmeasured)
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: SICA's overseer is a fresh call each check and carries state through a notes_for_next_iteration field it writes and reads back on the next call (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: a detached host keeps the agent provider running across a daemon restart, journals prompts to a file and replays detached output from a bounded buffer with backpressure, so a turn is not lost (unmeasured)

- sources/repos/Piebald-AI__claude-code-system-prompts.md: a short compaction variant keeps the user's words close to verbatim while condensing the assistant's own reasoning to what it concluded or produced (unmeasured)
- sources/repos/Qin-sor__agent-context-lab.md: a summary prompt variant orders every hard constraint in the task kept verbatim, one by one, beside the goal, done steps, key paths and findings, and open items (prompt; its result is compaction-dropped-constraint-text)
- sources/repos/VUAISec__ARCBench.md: predicts that reference-based (LRU) eviction drops a rule stated once and never cited, by construction, and runs it as a falsifiable arm at the same token allowance as FIFO (prediction, unmeasured)
- sources/repos/ZhiqiEliWang__compaction-integrity.md: the project page shows an agent honouring a session constraint, losing it to compaction, then violating it with no sign anything was lost
- sources/repos/ZhiqiEliWang__compaction-integrity.md: the prompt-only arm appends one line to a vendor compaction prompt asking to keep every session-level user constraint explicitly (its result is prompt-fixes-kept-under-40-percent, from the paper)
- sources/repos/affaan-m__ECC.md: a pre-compaction hook writes a model summary of the session transcript to the session file, so the next session starts from it (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: the agent reports context-window use, cached tokens included, and the client recommends a new session or summary at 90-95% and a handoff above 95% (draft, unmeasured)

## History
- 2026-11-15 s1: created as the unstated shared idea of checkpoint-at-milestones and memory-pressure-warning (their overlaps relation named it: "the agent writes state to disk before losing context")
- 2026-11-15 b3: bounded with MPBench; statement unchanged; the forced write is also an injection channel
- 2026-11-16 s2: hub review v2 applied (signed off): hub context-budget
- 2026-11-16 b7: refined with the scheduled-tasks docs; statement unchanged
- 2026-11-16 b9: refined with Cognition's multi-agent posts; statement unchanged
- 2026-11-16 b10: Agent Skills spec: implementation or technique added; statement unchanged
- 2026-11-16 b12: agreement-held-by-next-actions (technique) attached from DriftBench; statement unchanged
- 2026-11-16 b12: constraint-store-matters-for-carry-over (evidence+) attached; statement unchanged
- 2026-11-16 b12: refined with the instruction-survival compaction study; four findings attached; statement unchanged
- 2026-11-16 b13: handoff-tickets-omit-progress (evidence+) and harness-writes-progress-block (technique) attached from ImpasseBench; statement unchanged
- 2026-11-16 f-b12: instruction-survival line removed (verifier b12: it generalised the owner's own session configuration seen in his transcript, which the paper does not report; it stays in the consumption layer only); statement unchanged
- 2026-11-16 b14: message-ledger-before-delivery (technique) attached from pi-subagent-manager; statement unchanged
- 2026-11-16 b14: refined with Pydantic AI; statement unchanged
- 2026-11-16 b15: refined with OpenAI's compaction-summary misalignment reports; statement unchanged
- 2026-11-16 b20: refined with How Compaction Works in Pi (two lines); Sources line on log-compaction-per-run is under record-harness-version; statement unchanged
- 2026-11-16 b20: Sources line on harness-writes-progress-block from the agent stall-watchdog issue; statement unchanged
- 2026-11-16 b22: save-then-apply-copy-out (technique) attached from Sandcastle; statement unchanged
- 2026-11-16 b30: overlaps relation to learn-the-context-policy added (Context Language Models); statement unchanged
- 2026-11-16 b31: refined with the Claude Code memory docs; statement unchanged
- 2026-11-16 b31: typed-session-handoff and crash-snapshot-at-next-start (technique) attached from ai-memory; statement unchanged
- 2026-11-16 b31: extractive-checkpoint-before-compaction (technique) attached from Basic Memory; statement unchanged
- 2026-11-16 b31: refined with Gas Town (counted line; the Claude Code memory line from this batch moved into it); statement unchanged
- 2026-11-16 b32: refined with agent-context-lab; compaction-dropped-constraint-text (evidence+) and constraint-text-loss-no-violations (evidence-) attached; statement unchanged
- 2026-11-16 b32: refined with the C compiler post (counted line); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b36: refined with Codeman (counted line); statement unchanged
- 2026-11-16 f-b32: misalignment-reports counted-entry gloss gets back 'auto-compaction fires near the window limit' (verifier b32, log 4245: the b32 trim lost the compaction trigger point); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: fresh-session-from-gathered-file (technique) attached from the pi post; statement unchanged
- 2026-11-16 b41: refined with Anthropic's multi-agent research post; statement unchanged
- 2026-11-16 b42: refined with the side-constraint compaction paper (counted line); statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 b43: refined with the Claude Code hooks reference; statement unchanged
- 2026-11-16 b44: refined with Claude Code issue 89733; statement unchanged
- 2026-11-16 b46: refined with foreman; statement unchanged
- 2026-11-16 b48: refined with the HN agentic-setup thread; statement unchanged
- 2026-11-16 b49: child one-unit-per-fresh-session created; statement unchanged
- 2026-11-16 f-b43: hooks-reference compaction hook points moved here from post-compaction-state-reinjection (verifier b43, log 6312); statement unchanged
- 2026-11-16 b51: refined with SLUMP; commitments-store-recovered-faithfulness (evidence+) and commitments-brief-from-external-store (technique) attached; statement unchanged
- 2026-11-16 b57: refined with Superpowers; statement unchanged
- 2026-11-16 b58: refined with Anthropic's context engineering post; statement unchanged
- 2026-11-16 f-b51: ProjectGuard Implementations line removed (verifier b51, log 7637): the technique commitments-brief-from-external-store already carries it here; statement unchanged
- 2026-11-16 b63: anti-cheating-rules-lost-per-compaction, process-and-scope-rules-lost-most (evidence+) and reappend-original-task-after-summary (technique) attached and refined with the compaction-friendly benchmarks paper; statement unchanged
- 2026-11-16 b65: refined with the governance-decay compaction paper; six findings attached; statement unchanged
- 2026-11-17 b69: refined with the Temporal Python SDK; statement unchanged
- 2026-11-17 b69: bound line from vercel-labs/durable-harness; statement unchanged
- 2026-11-17 b72: refined with Beads; statement unchanged
- 2026-11-17 b73: refined with the Trail of Bits Claude Code config study; statement unchanged
- 2026-11-17 b74: refined with the Claude memory tool docs; statement unchanged
- 2026-11-17 b75: evidence attached from goose; statement unchanged
- 2026-11-17 b75: evidence attached from Posthorse; statement unchanged
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b86: refined with the Agile-V repo note; statement unchanged
- 2026-11-17 b87: refined with the Agile V skills repo note; statement unchanged
- 2026-11-17 b88: refined with the Codeman repo; statement unchanged
- 2026-11-17 b95: reinject-state-every-call (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the git-context-controller repo study
- 2026-11-17 f-b93: Implementations line from the OpenSpec repository, moved from one-unit-per-fresh-session (verifier b93, log 13783); statement unchanged
- 2026-11-17 b99: refined with the SICA repo study; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator persistent host; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b102: refined with the agent-context-lab repo note; statement unchanged
- 2026-11-17 f-b101: unforced-resume-gap-compressed (evidence+) attached (verifier b101, log 14606); signed-off statement unchanged
- 2026-11-17 b107: Implementations line from the ARCBench repo; statement unchanged
- 2026-11-17 b109: refined with the compaction-integrity repo study (two lines); late-constraints-survive-compaction attached; statement unchanged
- 2026-11-17 b110: standing-context-outside-history-or-rerendered (technique) and compaction-dropped-injected-preamble (evidence+) attached from the operator-memory repo study; statement unchanged
- 2026-11-17 b110: refined with the ECC repo study; statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
