---
name: Tool output states its own limits
aliases: [formatter overclaims, disclosed tool output, honest formatter]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: abstain-when-unsupported, type: supports, why: "an agent can only hedge a limit the tool output discloses"}
  - {to: summary-hides-the-gap, type: overlaps, why: "shared: text that hides its own incompleteness is taken as complete; differs: this one is a tool's returned text stating caps, that one a summary standing in for dropped context"}
  - {to: grade-by-world-evidence, type: supports, why: "a model verifier reading only the tool's words accepts what they claim; given the facts, it rejects the false answer"}
---
Text a tool returns states its own limits: a cap, a partial page, an estimate, which namespace an ID belongs to. Agents and model verifiers repeat whatever scope or certainty the text claims, even when the tool computed correctly.

## Implementations
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: a search tool truncates before summarizing, so its reported total never exceeds the cap (the case to avoid)
- notes/items/docs-claude-com-en-docs-claude-code-memory.md: on-demand instruction files over a character cap are cut with a note telling the agent to read the rest (unmeasured)
- notes/items/gh-swe-agent-mini-swe-agent.md: output over 10,000 characters is cut to its first and last 5,000 with a warning naming head, sed or grep (unmeasured)
- notes/items/arxiv-org-abs-2510-18270.md: the TestPrune note recommends reporting a narrow selected pass as "impact tests passed", never "tests pass"; CI and the reviewer stay the gate (inferred, unmeasured)
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: the note proposes naming environment-dependent tests by suffix so a partial test run prints what it skipped; only CI closes the gap (inferred)
- notes/items/arxiv-org-abs-2610-36114.md: agent frameworks truncate tool output silently by position: one keeps the first 500 characters, another removes the middle over 20k (unmeasured survey; the case to avoid)
- notes/items/arxiv-org-abs-2610-32110.md: in one retrieval system every tool computed the right answer while its formatter claimed a full-text search over a capped one, a capped page as the total, and an unlabelled estimate as exact
- +2 more like these: notes/items/gh-letta-ai-letta-code.md (capped reflection input); notes/items/gh-gitleaks-gitleaks-issues-2218.md (diff-limited check, inferred)
- notes/items/arxiv-org-abs-2610-32110.md: a verifier is only as good as the text it is given; adding one does not fix misleading tool output (the paper's claim, from the fixed-answer test)
- notes/items/gh-antfu-dev-container.md: a blocked request returns a stable code, a reason, a fix and whether the fix is host-side, so the agent knows what it cannot fix itself (unmeasured)
- notes/items/gh-trufflesecurity-trufflehog.md: auto mode forces HEAD..HEAD, so at push time it scans only the index, not the pushed commits, and its pass does not say so (read in code)
- notes/items/gh-ast-grep-ast-grep.md: agents often write malformed structural patterns, so a pattern error must be recorded as a tool failure, not as no match (the note's inference)
- notes/items/gh-zhen-bo-smell-check.md: an audit skill labels every finding's evidence rank (mechanical, semantic or estimate), so counted facts stay apart from judgment calls (no evaluation of the skill exists)
- notes/items/gh-trufflesecurity-trufflehog.md: auto mode forces HEAD..HEAD, so at push time it scans only the index, not the pushed commits (read in code); that its pass does not say so is inferred
- notes/items/gh-openai-codex-plugin-cc.md: codex-plugin-cc skips untracked files over 24 KB in reviewer context and labels them as skipped
- notes/items/gh-gersteinlab-locagent.md: name-based call edges link every imported function sharing a name, so they look like a call graph but are a guess; a graph shown to an agent should say it is approximate (inferred)
- notes/items/gh-yamadashy-repomix.md: Repomix's pack header tells the model what was included, what was removed and whether compression was applied (unmeasured)
- notes/items/gh-gastownhall-beads.md: Beads cuts capped injected memories at whole items with a banner saying how many were dropped and how to read the rest, and an unreadable store prints an unavailable banner, so empty and down look different
- notes/items/arxiv-org-abs-2601-10112.md: a graph pasted into the prompt as 'structured metadata' is treated by agents as authoritative, per the paper (unmeasured)
- notes/items/gh-wedow-ticket.md: a computed ready list silently hides an item whose dependency points at a missing ticket, with no warning, so a reader takes the list as complete (inferred, the case to avoid)
- notes/items/gh-vincentkoc-tokenjuice.md: the note asks that every output cut put the exit code first, give an inline omission count and point to the raw output; keep filters that drop lines with no marker are to avoid (unmeasured)
- notes/items/gh-vincentkoc-tokenjuice.md: a compaction footer telling the model not to rerun the command or change flags to recover omitted content blocks recovery when the cut was wrong (the case to avoid, unmeasured)
- sources/repos/Ataraxy-Labs__weave.md: a claims tool says no results means no entity holds two agents' claims, not that a later merge will be clean; the skill wants a verdict sentence per file, never a bare empty result (unmeasured)
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: list tools paginate at 20, bodies cut at 10000 characters end with a truncated marker, and a truncated result names which limits were reached (unmeasured)
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: LivePlan shows the advisor any observation over 5000 characters as its first and last 2500 with a truncated marker between
- sources/repos/JonathanGabor__evilgenie_inspect.md: bash and python tool output is middle-truncated to 3000 characters, head and tail kept, the budget halved between stdout and stderr when both appear
- sources/repos/MykytaStel__repopilot.md: each RepoPilot finding given to an agent carries an evidence card with source, scope and a Limits line saying what static evidence cannot prove (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a truncated tool result is followed by a notice to paginate or filter, else tell the user results may be incomplete; truncated file reads are retried in smaller chunks (unmeasured)
- sources/repos/RealLcz__MGM.md: logs for the diagnosing model are clipped to head and tail halves (60000, 30000, 20000 characters) with a 'middle omitted' marker in place of the cut (unmeasured)
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: tool responses over the token cap drop leading JSON list entries until they fit, with no notice, and plain text keeps the tail behind a bare '...' (the case to avoid)
- sources/repos/SWE-agent__SWE-agent.md: a command with empty output returns a message that it ran successfully and produced no output, so silence is not read as failure (unmeasured)
- sources/repos/T90REAL__PROBE.md: code over 12000 characters is cut in the middle with a marker, and the prompt tells the model the code may be truncated there (unmeasured)
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect cuts tool output over 16 KiB and tells the model the output was too long to display and what follows is a truncated version
- sources/repos/YawLabs__ctxlint.md: ctxlint's transcript audits read the 5 most recent transcripts up to 200000 lines and report that cut with the result, so a check cannot say clean from data it did not read (unmeasured)
- sources/repos/Zhen-Bo__smell-check.md: the report validator rejects any finding whose evidence rank is not mechanical, semantic or estimate, so the label cannot be skipped (unmeasured)
- sources/repos/Zhen-Bo__smell-check.md: on large scopes the skill warns about token cost, asks for confirmation and never auto-truncates; a stopped run writes a partial report plus the list of finished paths (unmeasured)
- sources/repos/anthropics__skills.md: node_mcp_server_v2.md caps responses at 25,000 characters by returning fewer items with next_offset pointing at the first item left out, never by cutting text (unmeasured)
- sources/repos/apple__container.md: a misnamed subcommand prints a service-down error, so the skill tells the agent to check the name before restarting anything and trust that error only when status agrees (unmeasured)

## History
- 2026-11-16 b19: created from the formatter-overclaim paper; no idea held that a tool's report text, not its computation, can mislead the agent and its verifier
- 2026-11-16 b19: refined with the tool-output delivery-loss paper; statement unchanged
- 2026-11-16 b20: refined with antfu/dev-container; statement unchanged
- 2026-11-16 f-b19: disclosed-formatter-cut-overclaims also attached as evidence- and derived-value-loses-estimate-label changed to evidence- (verifier b19: disclosure did not carry to provenance, derived values or tagged IDs); statement unchanged
- 2026-11-16 b23: refined with mini-swe-agent; statement unchanged
- 2026-11-16 b30: language-server-silently-partial (evidence+) attached from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b31: refined with the Claude Code memory docs; statement unchanged
- 2026-11-16 b31: refined with Entire's agentic-search post; statement unchanged
- 2026-11-16 b31: refined with Letta Code; statement unchanged
- 2026-11-16 b36: status-signals-labelled-by-source (technique) attached from Codeman; statement unchanged
- 2026-11-16 b36: refined with gitleaks #2218 (counted line; the Letta line moved into it and one gloss shortened for room, wording only); range-scan-silent-scope-gaps (evidence+) attached; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code agent view docs; statement unchanged
- 2026-11-16 b44: not-logged-distinct-from-empty (technique) attached from agent-trace-integrity; statement unchanged
- 2026-11-16 b45: Implementations line from the pi-cowboy study; statement unchanged
- 2026-11-16 b50: refined with TestPrune; statement unchanged
- 2026-11-16 b54: list-what-was-cut (technique) attached from PR-Agent; statement unchanged
- 2026-11-16 f-b47: refined with TruffleHog (verifier b47, log 7024: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b50: TestPrune line marked as the note's advice, not TestPrune's practice (verifier b50, log 7478); statement unchanged
- 2026-11-16 f-m-b47b: lines reordered to fit the cap with every uncounted line at 30 words or fewer (verifier m-b47b; the df40e62 shortest-first reorder had no log or History line): the founding 2610-32110 formatter line counted again, with the +2 count line in the first 8; 2610-32110 verifier, antfu and TruffleHog placed after it; text unchanged
- 2026-11-16 b56: refined with ast-grep; statement unchanged
- 2026-11-16 b57: refined with smell-check; statement unchanged
- 2026-11-16 f-fix-b51: TruffleHog line marks 'its pass does not say so' as inferred (verifier fix-b51, log 8206); statement unchanged
- 2026-11-16 b66: refined with the LocAgent repo study; statement unchanged
- 2026-11-17 b71: refined with Repomix; statement unchanged
- 2026-11-17 b72: refined with Beads; statement unchanged
- 2026-11-17 b74: refined with RIG; statement unchanged
- 2026-11-17 f-b74: verifier b74 (log 11325): the gh-wedow-ticket line written as a bare line after History moved into ## Implementations, stray heading text removed; statement unchanged
- 2026-11-17 b81: overlaps relation added to summary-hides-the-gap (created from CliffCompaction); statement unchanged
- 2026-11-17 b81: evidence-status-label-pinned (technique) attached from the Awesome Pi index; statement unchanged
- 2026-11-17 b81: stale-ref-reported-not-refound and hit-test-before-click (technique) attached from vercel-labs/agent-browser; statement unchanged
- 2026-11-17 b83: refined with tokenjuice; silent-compaction-cut-looked-complete (evidence+) attached; statement unchanged
- 2026-11-17 b88: refined with the weave repo copy; statement unchanged
- 2026-11-17 b90: refined with the chrome-devtools-mcp repo; statement unchanged
- 2026-11-17 b96: refined with the LivePlan repo; statement unchanged
- 2026-11-17 b96: refined with the evilgenie_inspect repo; statement unchanged
- 2026-11-17 b99: refined with the RepoPilot repo study (evidence cards); statement unchanged
- 2026-11-17 b99: refined with the RepoPilot repo study (result bound); statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b103: refined with the MGM repo study; statement unchanged
- 2026-11-17 b103: refined with the tool-description replication package; statement unchanged
- 2026-11-17 b104: refined with the SWE-agent repo study; statement unchanged
- 2026-11-17 b105: refined with the PROBE repo study; statement unchanged
- 2026-11-17 f-b99: RepoPilot result-bound line removed (verifier b99, log 14406): a specific bound-and-narrow mechanism is a technique, now oversized-result-becomes-narrowing-error; signed-off statement unchanged
- 2026-11-17 f-b101: patch-cuts-point-to-the-rest (technique) attached, moved from summary-hides-the-gap (verifier b101, log 14538); signed-off statement unchanged
- 2026-11-17 f-b102: warm-language-server-inline-hits detached, moved to tool-interface-is-context (verifier b102, log 14687); signed-off statement unchanged
- 2026-11-17 f-b102: estimated-from-truncated-reads attached as evidence-; rewording filed with ./sb propose (verifier b102, log 14735); signed-off statement unchanged
- 2026-11-17 b107: Implementations line from the Inspect repo; statement unchanged
- 2026-11-17 b108: Implementations line from the ctxlint repo study
- 2026-11-17 b109: refined with the smell-check repo study (two lines); statement unchanged
- 2026-11-17 b110: segment-long-trajectory-mark-incomplete (technique) attached from the swe-marathon repo study; signed-off statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the apple/container repo; statement unchanged
