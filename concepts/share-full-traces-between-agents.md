---
name: Give a receiving agent what its role needs
aliases: [share full agent traces]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: single-writer-agents, type: overlaps, why: "both answer conflicting unstated choices between agents on one task; this one carries what the receiving role needs, that one makes responsibility for each change explicit"}
  - {to: shared-work-view-carries-coordination, type: overlaps, why: "shared: agents on one task need each other's relevant work; differs: that one gives parallel writers a current view, this one carries what a receiving role needs in sequence"}
---
When an agent helps with or takes over existing work, give it what its role needs: relevant decisions, status, blockers and a path to the originals. A brief, summary, excerpts or full trace can serve if meaning and force survive.

## Implementations
- bound: notes/items/cognition-ai-blog-dont-build-multi-agents.md: the same vendor's follow-up reports its reviewer works best with a clean context that reads only the diff, against sharing full traces
- bound: notes/items/anthropic-com-engineering-multi-agent-research-system.md: the lead sends each subagent a structured brief, not its trace; vague briefs caused duplicated work (unmeasured)
- bound: notes/items/arxiv-org-abs-2607-00053.md: on escalation to a stronger model, SWE-Router restarts it from the original prompt without the weak model's turns, citing that the weak model's reasoning biases it toward the same mistakes (cited, not measured)
- notes/items/gh-openai-openai-agents-python.md: the default handoff filter collapses prior turns into one summary and drops raw tool calls, outputs and reasoning, so exact tool output is lost (the case to avoid; inferred risk)
- notes/items/gh-tintinweb-pi-subagents.md: children get no parent trace by default, only by an explicit mode; the inherited conversation keeps user and assistant text and compaction summaries but drops all tool results (the case to avoid; unmeasured)
- notes/items/code-claude-com-docs-en-agent-teams.md: a spawned teammate loads project instructions, MCP servers, skills and the lead's spawn prompt, but not the lead's conversation history (the case to avoid, unmeasured)
- sources/repos/Arize-ai__phoenix.md: a subagent gets only a task message in a fresh context, so the caller is told to pass IDs, time ranges and other details explicitly (the message-only design; the case to avoid, unmeasured)
- sources/repos/Qijia-He__agent-budget-control.md: escalation to the strong model is a cold restart with the plain prompt and no error context; a variant showing the weak model's code and error is kept only as an experiment (unmeasured) (the case to avoid)
- +21 more like these: notes/items/cognition-ai-blog-dont-build-multi-agents.md; notes/items/gh-nicobailon-pi-subagents.md; notes/items/arxiv-org-abs-2611-02440.md; notes/items/gh-stanford-iris-lab-meta-harness.md; notes/items/anthropic-com-engineering-multi-agent-research-system.md; notes/items/cognition-com-blog-multi-agents-working.md; notes/items/arxiv-org-abs-2608-24358.md; notes/items/gh-langchain-ai-deepagents.md; notes/items/code-claude-com-docs-en-agent-teams.md; sources/repos/Infini-AI-Lab__hermit.md; sources/repos/Qijia-He__agent-budget-control.md; sources/repos/THU-Agent__continual-harness-evolution.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/affaan-m__ECC.md; sources/repos/agentclientprotocol__agent-client-protocol.md; sources/repos/akitaonrails__ai-memory.md; sources/repos/astral-sh__uv.md; sources/repos/bmad-code-org__BMAD-METHOD.md; sources/repos/championswimmer__pi-subagent-manager.md; sources/repos/openai__codex-plugin-cc.md; sources/repos/openai__openai-agents-python.md
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: the post's first principle; copying the task into two subagents still left them making different unstated style choices (a toy example, unmeasured)
- notes/items/gh-nicobailon-pi-subagents.md: a fork child copies the parent transcript verbatim, reusing the parent's prompt cache; a fresh child gets only its agent prompt and allowed project context (unmeasured; the note warns forking leaks the transcript into a checker)
- notes/items/arxiv-org-abs-2611-02440.md: a task author given the full multi-session episode covered more requirements than one given the first message or first session; no numbers in the note
- notes/items/gh-stanford-iris-lab-meta-harness.md: the optimizer skill forbids delegating to subagents because "constraints get lost" (unmeasured)
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: subagents write artifacts to a filesystem and pass back references, so the lead never relays retold content (unmeasured)
- notes/items/cognition-com-blog-multi-agents-working.md: manager agents without codebase context are over-prescriptive and assume children share their state, and children do not report back unless told to (vendor observation, unmeasured)
- notes/items/arxiv-org-abs-2608-24358.md: what crosses a model boundary is a design variable separate from routing, which only picks the next model; raw, summary and dropped traces were compared
- notes/items/gh-langchain-ai-deepagents.md: an optional forked subagent replays the parent's compacted history with a preamble saying it is the subagent; without a tool-listing note the model refused to delegate (code comment, unmeasured)
- notes/items/code-claude-com-docs-en-agent-teams.md: a spawned teammate loads project instructions, MCP servers, skills and the lead's spawn prompt, but not the lead's conversation history
- sources/repos/Infini-AI-Lab__hermit.md: Hermit's attached-delegation pattern attaches the requester's exact words and tool outputs verbatim; the sub-agent trusts the attachment over any retelling and reports contradictions (unmeasured)
- sources/repos/Qijia-He__agent-budget-control.md: escalation to the strong model is a cold restart with the plain prompt and no error context; a variant showing the weak model's code and error is kept only as an experiment (unmeasured)
- sources/repos/THU-Agent__continual-harness-evolution.md: two vendored proposer setups disagree: one bans subagents because constraints get lost, another delegates analysis and implementation to one subagent each (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a coordinator quotes the user's exact approval words in a worker's prompt, since the worker's safety check sees only its own transcript (unmeasured)
- sources/repos/affaan-m__ECC.md: a sub-agent knows only the literal query, not its purpose, so the orchestrator questions each return and sends it back for follow-ups, at most 3 cycles (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: a session fork gives a side task such as a summary or PR description the full current context without adding to the user's history (unmeasured)
- sources/repos/akitaonrails__ai-memory.md: cross-harness continuity passes a portable ledger of visible messages, completed tools and compaction boundaries rather than converting one harness's transcript into another's; hidden reasoning is excluded (unmeasured)
- sources/repos/astral-sh__uv.md: the fix step resumes the reproduction agent's saved session and reads a shared investigation file each earlier step rewrote, beside schema-checked JSON results (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's multi-persona mode hands every standing persona subagent the whole room each round; mailbox-style agent teams proved point-to-point, so the lead must relay turns (unmeasured)
- sources/repos/championswimmer__pi-subagent-manager.md: a forked child gets a frozen copy of its parent's conversation, minus the parent's system prompt, errored or aborted turns and unmatched tool calls (unmeasured)
- sources/repos/openai__codex-plugin-cc.md: a session moves from one coding agent to another by importing the host's JSONL transcript into a resumable thread, with the source path checked to lie under the host's projects directory (unmeasured)
- sources/repos/openai__openai-agents-python.md: the repository's nested handoff history collapses the prior agent's tool calls, outputs and reasoning into one wrapped summary instead of forwarding them; an opt-in beta, off by default (the case to avoid, unmeasured)

## History
- 2026-11-16 f-b9: created from Cognition's multi-agent posts (verifier b9: trace sharing is a separate claim from single-writer-agents); the trace-sharing Implementations line and the clean-context bound moved here from single-writer-agents
- 2026-11-16 b14: refined with pi-subagents; statement unchanged
- 2026-11-16 b14: refined with the OpenAI Agents SDK; statement unchanged
- 2026-11-16 b15: refined with tintinweb/pi-subagents; statement unchanged
- 2026-11-16 f-b15: tintinweb/pi-subagents line marked as the case to avoid (verifier b15: no trace by default and an inherited trace that drops tool results is the failure the idea warns against, not a realization); statement unchanged
- 2026-11-16 b27: refined with SessionFarmer; statement unchanged
- 2026-11-16 b32: refined with the Meta-Harness repo; statement unchanged
- 2026-11-16 b41: bounded with Anthropic's multi-agent research post (structured brief, and artifacts passed by reference); delegation-sufficiency-check (technique) attached; statement unchanged
- 2026-11-16 b51: raw-trace-best-handoff (evidence+) and handoff-view-failure-modes (evidence-) attached from Handoff Debt; supports relation from the new score-resumption-after-handoff; statement unchanged
- 2026-11-16 b52: prior-edit-history-doubled-overwrites (evidence-) attached from ParallACT; separate requests, so outside the statement's one-task scope; statement unchanged
- 2026-11-16 b52: refined with Cognition's multi-agents-working post; advisor-gets-forked-context attached; statement unchanged
- 2026-11-16 b59: refined with The Handoff Tax; raw-trace-hurt-escalation and model-change-disclosure-little-gain (evidence-), raw-trace-helped-downshift and late-requirements-favour-receiver (evidence+) attached; rewording proposed; statement unchanged
- 2026-11-16 b60: refined with Deep Agents; statement unchanged
- 2026-11-17 b72: refined with Claude Code agent teams docs; statement unchanged
- 2026-11-17 b75: refined with SWE-Router (bound); statement unchanged
- 2026-11-17 f-b72: verifier b72 (log 11111): agent-teams line marked as the case to avoid
- 2026-11-17 b88: refined with the Phoenix repo; statement unchanged
- 2026-11-17 f-b88: verifier b88 (log 13195): Phoenix message-only subagent handoff line marked the case to avoid; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b102: refined with the agent-budget-control repo; statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-17 f-b102: agent-budget-control cold-restart line marked the case to avoid (verifier b102, log 14724): withholding the earlier trace is the message-only handoff the idea argues against; signed-off statement unchanged
- 2026-11-17 f-b102: refined with the claude-code-system-prompts coordinator prompt (verifier b102, missed item at log 14654); signed-off statement unchanged
- 2026-11-17 b110: refined with the ECC repo study; statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b115: refined with the uv repo study; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; signed-off statement unchanged
- 2026-11-17 b118: refined with the pi-subagent-manager repo study; statement unchanged
- 2026-11-17 f-b120: overlaps relation to shared-work-view-carries-coordination (verifier b120, log 16803); signed-off statement unchanged
- 2026-11-17 b127: fork-resume-predecessor-session (technique) attached from the Gas Town repo study; statement unchanged
- 2026-11-18 b146: refined with the codex-plugin-cc repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 b160: Implementations line from the pi-subagents repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21269): sources/repos/tintinweb__pi-subagents.md line removed: the notes/items/gh-tintinweb-pi-subagents.md line already holds the inherited conversation dropping tool results; a second study of one repository is not a second source; statement unchanged
- 2026-11-18 c: handoff-keeps-words-loses-force demoted to finding handoff-keeps-words-loses-force, attached here (An observed failure ('words can survive while its force is lost') of a summarized handoff, which is the case share-full-traces-between-agents warns against by passing 'the full trace ... not just a task message'.)
- 2026-11-16 p: owner accepted proposal share-full-traces-between-agents@b59; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to single-writer-agents); relation why (to shared-work-view-carries-coordination)
- 2026-11-26 p: owner accepted proposal share-full-traces-between-agents@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-11-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
