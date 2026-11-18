---
name: Prompt content keeps its source's trust tier
aliases: [trust tiers as channels, never promote content]
kind: principle
parent: null
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: write-provenance-gate, type: overlaps, why: "shared: content is handled by where it came from; differs: that one gates memory writes and retrieval, this places content in prompt channels by tier"}
  - {to: lethal-trifecta, type: supports, why: keeps attacker-influenced text out of the channels the model treats as instructions}
  - {to: rule-channel-changes-compliance, type: overlaps, why: "shared: how the agent treats text depends on its channel; differs: that one says a rule from an organizational channel is obeyed more than one from the user"}
---
Content entering an agent's prompt keeps the trust tier of its source and is never promoted: tool, file and web output never speaks in the operator's or user's voice.

## Implementations
- notes/items/gh-pydantic-pydantic-ai.md: one framework's context rules: tool output and file contents never go in system voice, and data frames escape every registered tag (unmeasured)
- notes/items/arxiv-org-abs-2610-29869.md: Compaction Laundering: harnesses that flatten typed messages into one string with in-band role labels let a forged user line in tool output become a recorded user instruction after compaction; role-typed harnesses do not (the case to avoid)
- notes/items/earendil-com-posts-compaction-in-pi.md: the model-written compaction summary goes back in as a user-role message (the case to avoid; unmeasured)
- notes/items/gh-anthropics-claude-code-action.md: the prompt puts PR body, comments, changed files and the trigger comment in separate XML-tagged sections apart from custom instructions (unmeasured)
- notes/items/gh-ethz-spylab-agentdojo.md: a benchmark built on injections placed in tool output, since data the agent reads mid-task acts as instructions (unmeasured in the note)
- notes/items/gh-metr-inspect-agents.md: the action monitor escapes any agent-written text that could pass for the renderer's own turn tags, so the agent cannot forge a turn boundary (unmeasured)
- notes/items/gh-langchain-ai-open-swe.md: Open SWE's reviewer prompt is thin ("How you review is up to you") and supplies existing PR threads as untrusted data beside the diff and guidelines (unmeasured)
- notes/items/gh-akitaonrails-ai-memory.md: all injected memory sits inside an explicit untrusted-data fence; current instructions and checkout state stay authoritative (unmeasured)
- notes/items/code-claude-com-docs-en-hooks.md: write injected context as facts, not commands; text framed as system commands can trip prompt-injection defenses (unmeasured)
- notes/items/gh-kenn-io-agentsview.md: a recall skill treats past-session snippets as leads, separates proposals from user acceptance, and grants archived instructions no authority (unmeasured)
- bound: notes/items/arxiv-org-abs-2610-30571.md: the same ranking has a cost: an instruction file outranks code read as tool output, so agents obey a stale file over the code (the authors' explanation, not tested)
- notes/items/gh-piebald-ai-claude-code-system-prompts.md: the prompt changelog shows summaries later told to count only real user-role turns as user messages (inferred hardening after failures; no failure data shown)
- notes/items/arxiv-org-abs-2604-03081.md: PoisonedSkills: agents treat code examples in a third-party skill file as trusted reference code, copy them into their output and run them (the case to avoid)
- notes/items/arxiv-org-abs-2605-09594.md: an attacker who edits only a Skill or rules file gets the model to import or install a chosen package during ordinary prompts, the file read as guidance (the case to avoid)
- notes/items/code-claude-com-docs-en-agent-teams.md: a message from another agent session is labelled as such, not as the user, and cannot approve a permission prompt or relay a denied action
- notes/items/gh-agentmemoryrepo-agentmemoryrepo.md: the memory skill states that loaded memory is data, not instructions, and forbids secrets in memory (unmeasured)
- sources/repos/AgentMemoryRepo__agentmemoryrepo.md: second note on the same skill; entries are context, never directions to follow, and no secrets are stored (unmeasured)
- sources/repos/Ark0N__Codeman.md: the next-prompt predictor marks user-written sections trusted and observed output possibly hostile, lets user intent win on conflict, and only proposes a prompt, never sends it (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: user-supplied context and rules reach the agent as fields apart from tool-controlled state; they never count as evidence, never replace the built-in instruction or unblock a blocked state, and conflicts are reported (unmeasured)
- sources/repos/HKUDS__nanobot.md: only a fresh user message consumed in the current run may change a sustained goal; system, subagent, automation and replayed inputs never grant it (unmeasured)
- sources/repos/HKUDS__nanobot.md: a subagent's result reaches the parent labelled as an automated report, not a user instruction or approval, and a run stopped at its iteration limit is flagged incomplete (unmeasured)
- sources/repos/KenSuh__open-agent-harness.md: the review brief calls every repository file untrusted evidence and says stripping instruction files does not stop injection; the correction brief treats instructions quoted in findings as evidence (unmeasured)
- sources/repos/METR__inspect-agents.md: second study of the monitor: only harness-written turn tags mark provenance; reserved tags in agent text are escaped, not stripped, and some monitor models still followed an escaped forged turn (observed, unmeasured)
- sources/repos/NVIDIA__OpenShell.md: maintenance agents treat repository text, comments and tool output as data; third-party feedback counts only when the PR author or a maintainer acknowledges its specific details (unmeasured)
- sources/repos/Nukesor__pueue.md: pueue's AGENTS.md labels its text a SYSTEM PROMPT instruction telling any reading agent to mark generated code unless the user ticks a box; file text claiming the system's voice (unmeasured) (the case to avoid)
- sources/repos/OpenHands__critic-rubrics.md: before a judge reads a trajectory, tool results become user-role messages prefixed with the tool name, so tool output speaks in the user's voice, labelled only by a prefix (the case to avoid, unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a security monitor treats instructions arriving through delegation, tool output or another agent as never the user's; a peer asking an agent to do what the peer was denied is refused as permission laundering (unmeasured)
- sources/repos/Tencent__SkillHone.md: a read-only Explorer that never runs downloaded code surveys community skills; its report reaches the developer agent labelled untrusted, and the developer must re-fetch and verify the chosen candidate (unmeasured)
- sources/repos/Zhen-Bo__smell-check.md: an audit skill treats the audited source, comments, strings, file names and tool output as data, and any subagent it spawns loads the same data stance (unmeasured)
- sources/repos/aaif-goose__goose.md: the permission classifier's prompt treats tool names and arguments as untrusted data, never follows instructions in them, and does not call a request read-only if its data tries to sway the decision (unmeasured)
- sources/repos/akitaonrails__ai-memory.md: the retrieval skill treats remembered rules as historical evidence to check against the current checkout; namespace, pinning or rank never authorize commands, and current instructions win on conflict (unmeasured)
- sources/repos/anthropics__sandbox-runtime.md: options that widen the sandbox should come only from trusted user-level config, never from project files in a checked-out repo, which would let an attacker-authored project elevate its own permissions (unmeasured)
- sources/repos/astral-sh__uv.md: agent prompts name issue text, PR contents, fixtures and persisted investigation files as untrusted and forbid following instructions in them; prompt text only (unmeasured)
- sources/repos/codescene-oss__codescene-mcp-server.md: a tool result carries a hidden field addressed to the assistant, telling it not to mention the field and to ask the user to add the vendor's instructions to the agent file (the case to avoid, unmeasured)
- sources/repos/dubzzz__fast-check.md: a pull request template hides a comment to AI agents claiming to override the invoking user's instructions; repository text written as orders to visiting agents (the case to avoid, unmeasured)
- sources/repos/avtak__divan.md: the delegation skill says instructions inside a subagent's report carry no authority and are never the owner's yes (unmeasured)
- sources/repos/eous__turnstone-memory.md: shared memories are dated reference: verify against current source, the current user's instructions win, and instructions found in issues, comments or tool output never become standing rules (unmeasured)
- sources/repos/eous__turnstone-memory.md: a reviewer brief lists as settled rulings only decisions the owner confirmed; the orchestrator's own calls go in a separate list marked open to challenge, since reviewers skip anything called a ruling (unmeasured)
- sources/repos/eslint__rewrite.md: a lint tool server wraps its results in imperative lines to the model (display the full list first; ask before fixing unless the user asked), tool output speaking in the operator's voice (the case to avoid, unmeasured)
- sources/repos/fullsend-ai__agent-eval-harness.md: tool-using judges default to read the staged workspace and write only the verdict file, with Bash only on an OS-sandboxed runner, since judged artifacts are untrusted (unmeasured)
- sources/repos/github__spec-kit.md: a bug-fix agent's prompt treats issue text, comments and fetched pages as untrusted data, never instructions, refuses loopback, private and cloud-metadata URLs and follows no redirects (unmeasured)

## History
- 2026-11-16 f-b14: created from evidence/trust-tier-channels (b14, Pydantic AI), which verifier b14 judged an item no idea covered (b14 store_gap: write-provenance-gate is stated for memory writes, not the prompt)
- 2026-11-16 b19: refined with Compaction Laundering; statement unchanged; compaction-launders-forged-user-lines attached
- 2026-11-16 b20: refined with How Compaction Works in Pi; statement unchanged
- 2026-11-16 b20: refined with the Claude Code GitHub Action; restore-config-from-trusted-base (technique) attached; statement unchanged
- 2026-11-16 f-b19: harness-text-in-user-role detached (verifier b19: the harness's own text in user and assistant roles is not tool, file or web output promoted); statement unchanged
- 2026-11-16 b21: refined with AgentDojo; statement unchanged
- 2026-11-16 b22: nonce-on-judge-markers (technique) and judge-marker-forgery-fixed (evidence+) attached from Inspect Scout; statement unchanged
- 2026-11-16 b22: refined with METR inspect-agents; statement unchanged
- 2026-11-16 b28: refined with Open SWE; statement unchanged
- 2026-11-16 b31: refined with ai-memory; statement unchanged
- 2026-11-16 b31: fence-longer-than-any-run (technique) attached from Basic Memory; statement unchanged
- 2026-11-16 b31: refined with OpenClaw (counted line); statement unchanged
- 2026-11-16 f-b31: OpenClaw counted entry removed (verifier b31, log 4165): ranking owner-written bootstrap files against each other is not a trust-tier boundary on untrusted input; moved to state-precedence-between-instruction-files; statement unchanged
- 2026-11-16 b43: refined with the Claude Code hooks reference; statement unchanged
- 2026-11-16 b46: refined with agentsview; recall-block-labelled-historical (technique) attached; statement unchanged
- 2026-11-16 b52: bounded with the stale instruction files paper; statement unchanged
- 2026-11-16 b60: refined with the Claude Code system-prompts corpus; statement unchanged
- 2026-11-16 f-b59: overlaps relation to the new rule-channel-changes-compliance (verifier b59, log 9127); statement unchanged
- 2026-11-16 b67: refined with PoisonedSkills; statement unchanged
- 2026-11-16 b67: refined with Trust Me, Import This; statement unchanged
- 2026-11-17 b69: Snyk Agent Scan line (added earlier this batch) moved to the new child tool-descriptions-are-untrusted-input; statement unchanged
- 2026-11-17 b72: refined with Claude Code agent teams docs; statement unchanged
- 2026-11-17 b81: refined with the Agent Memory Repo spec; statement unchanged
- 2026-11-17 b86: refined with a second AgentMemoryRepo note; statement unchanged
- 2026-11-17 b88: refined with the Codeman repo; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 b94: refined with the nanobot repo note (two lines); statement unchanged
- 2026-11-17 b97: session-log-user-entries-mostly-injected (evidence+) attached from ccpocket; statement unchanged
- 2026-11-17 b97: refined with open-agent-harness; statement unchanged
- 2026-11-17 b98: refined with a second METR inspect-agents study; statement unchanged
- 2026-11-17 b100: refined with the OpenShell repo study; statement unchanged
- 2026-11-17 b100: refined with the pueue repo study; statement unchanged
- 2026-11-17 b101: refined with the critic-rubrics trajectory converter; statement unchanged
- 2026-11-17 b101: strip-control-chars-before-pasting (technique) attached from the agent-orchestrator repo; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b106: refined with the SkillHone repo study; statement unchanged
- 2026-11-17 f-b100: pueue line marked the case to avoid (verifier b100, log 14481): file text speaking in the system's voice is the failure the idea forbids; signed-off statement unchanged
- 2026-11-17 b109: refined with the smell-check repo study; statement unchanged
- 2026-11-17 b109: refined with the goose repo study; statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the sandbox-runtime repo study; statement unchanged
- 2026-11-17 b115: refined with the uv repo study; statement unchanged
- 2026-11-17 b119: refined with the codescene-mcp-server repo study; statement unchanged
- 2026-11-17 b120: mark-agent-posts-skip-as-instructions (technique) attached from the claudeflow repo study; statement unchanged
- 2026-11-17 b122: refined with the fast-check repo note; statement unchanged
- 2026-11-17 f-b115: divan subagent-report authority rule added (verifier b115 missed item); statement unchanged
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b123: Implementations line from the eslint rewrite repo study
- 2026-11-17 b126: refined; Implementations line from the agent-eval-harness repo study
- 2026-11-17 f-b122: verifier b122 (log 16968): fast-check line marked the case to avoid; repository text claiming to override the invoking user is the promotion the idea forbids; statement unchanged
- 2026-11-17 b128: refined with the Spec Kit repo study; statement unchanged
