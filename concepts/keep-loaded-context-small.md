---
name: Keep what is loaded every turn small
aliases: [loaded-context budget]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations: []
---
Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.

## Implementations

- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros fixed self-review context overflow with a bounded review pack ranked by import-graph centrality (unmeasured)
- notes/items/claude-com-blog-seeing-like-an-agent.md: Claude Code moved self-knowledge from a docs link that pulled in large chunks to a subagent that searches in its own context and returns only the answer
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: subagents that answer bounded questions and never run in parallel keep investigation out of the main agent's history (unmeasured)
- notes/items/agents-md.md: AGENTS.md is one always-loaded file holding only what an agent needs that a human README would not (build, test, conventions) (unmeasured)
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: an unwatched background agent gets only verify, a no-push git tool and allowlisted Bash, since more tools add unpredictability (unmeasured)
- notes/items/gh-tintinweb-pi-subagents.md: a child's prompt starts with the parent's system prompt verbatim so the cached prefix is reused, cut before the parent's skills so none arrive twice (unmeasured)
- notes/items/gh-tintinweb-pi-subagents.md: a per-agent memory file is injected only up to its first 200 lines (unmeasured)
- notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md: Stripe scopes rule files to folders, attached as the agent walks the tree, keeps global rules rare, and gives each agent a small subset of about 500 tools (unmeasured)
- +8 more like these: notes/items/gh-balanov-uncut.md (four-sentence system prompt); notes/items/gh-microsoft-debug-gym.md (per-block cap); notes/items/arxiv-org-abs-2510-00615.md (outcome-tuned compression); notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md (per-route skill references); notes/items/arxiv-org-abs-2610-11007.md (under dilution, appending every useful rule loses value without limit; theory); notes/items/gh-ace-agent-ace.md (prompt-only budget; avoid); notes/items/gh-alexparamonov-pi-subagents-lite.md (guidance moved from tool descriptions to results); notes/items/gh-githubnext-gh-cao-issues-1578.md
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: a coordinator agent tracks two things per item, still working and solved, and never reads worker transcripts to learn why (unmeasured)
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: pi keeps its system prompt and four tools (read, write, edit, bash) under 1,000 tokens to control exactly what enters context (unmeasured)
- notes/items/arxiv-org-abs-2408-08435.md: an archive pasted whole into every proposer prompt grows without bound and will crowd the context after tens of entries; cap or summarize it (unmeasured)
- notes/items/gh-resharma-contextcov.md: each instruction segment is compressed by a model into one sentence keeping its heading context, a candidate smaller form of the rules (untested)
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: tool choice degrades past 30 to 50 tools (stated without method, unmeasured)
- +2 more from lanes b39-b42 (listed without their own line): notes/items/addyosmani-com-blog-audit-your-agent-files.md (rule per mistake, file grows, adherence drops; cut it back); notes/items/arxiv-org-abs-2606-30560.md (start-loaded cost scales with steps, inferred)
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: the one file loaded into every session is the harness's highest-leverage part, so it holds only what every task needs (unmeasured)
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: more instructions make the model ignore all of them a little more (uniform neglect); the framing that blames depends on the wrapper version (unmeasured)
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: the authors' own root instructions file grew from 88 to 278 lines in about a year, after one import commit (the case to avoid)
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: four ways long context fails, a bad fact kept referenced, base knowledge crowded out, extraneous material shaping output, and conflicting tools or instructions (unmeasured)
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: six fixes named (augmentation, tool loadout, quarantine in a blank-history subagent, pruning, offloading to files, summarization); in DSPy four of them add about 16 lines to a ReAct loop (unmeasured)
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: pruning old turns with a small model breaks prompt caching and adds a model call per turn, a cost for little measured gain (unmeasured)
- notes/items/gh-mksglu-context-mode.md: 'think in code': the agent writes a script that reads data and prints only a summary, so only stdout enters context (unmeasured)

## History
- 2026-11-15 s1: created as the unstated shared idea of small-always-loaded-layer and bounded-recent-memory (their overlaps relation named it: "what is loaded every turn stays small because of context cost")
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; a budget applied to task context, not only memory
- 2026-11-16 s2: hub review v2 applied (signed off): hub context-budget; relations to memory-trades-accuracy-for-cost dropped
- 2026-11-16 b5: refined with "Seeing like an agent"; statement unchanged; a subagent keeps lookup bulk out of the main context
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 b9: per-turn-reinjection-cost (evidence+) and prompt-cuts-reverse-on-hard-tasks (evidence-) attached from g-harness-evals; statement unchanged
- 2026-11-16 b9: refined with Cognition's multi-agent posts; statement unchanged
- 2026-11-16 b9: history-reread-dominates-cost (evidence+) attached from the agent token consumption paper; statement unchanged
- 2026-11-16 b10: tokens-track-turns (evidence+) attached from the harness-evolution study; statement unchanged
- 2026-11-16 b10: refined with the AGENTS.md format note; statement unchanged
- 2026-11-16 b11: rag-ties-full-context attached (MemDelta); statement unchanged
- 2026-11-16 b11: each-experience-form-adds-a-failure attached (agent-skills study); statement unchanged
- 2026-11-16 b11: trim-check-output-to-errors (technique) attached; statement unchanged
- 2026-11-16 b12: cap-output-with-removed-count (technique) attached; statement unchanged
- 2026-11-16 b12: one-restatement-helps-more-do-not (evidence+) attached; statement unchanged
- 2026-11-16 f-b11: refined with Spotify feedback loops (verifier b11 missed item); statement unchanged
- 2026-11-16 b14: triage-doc-lines-after-enforcing (technique) attached from codemyrules; statement unchanged
- 2026-11-16 b14: count-loaded-tokens-apart (technique) attached from codemyrules; statement unchanged
- 2026-11-16 b14: raw-spec-in-context-lowered-pass (evidence+) attached from Commit0; statement unchanged
- 2026-11-16 b14: condense-command-output and never-larger-than-raw (techniques) attached from rtk; statement unchanged
- 2026-11-16 b15: refined with tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b15: refined with tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b15: agent-facing-tool-output (technique) attached from knip; statement unchanged
- 2026-11-16 b16: more-prompt-context-barely-moved-mutants (evidence+) attached from the LLM-versus-rule mutation study; statement unchanged
- 2026-11-16 b18: dropped-context-tied-skeletons (evidence+) attached from the act-context study; statement unchanged
- 2026-11-16 b18: memory-systems-hurt-by-volume (evidence+) attached from VibeMemBench; statement unchanged
- 2026-11-16 b18: stable-prefix-first-for-caching (technique) attached from FrugalEvo; statement unchanged
- 2026-11-16 b18: preamble-times-steps-sets-bill (evidence+) attached from What Does a Harness Buy?; statement unchanged
- 2026-11-16 b18: lossless-trace-interning (technique) attached from System1-Arena; statement unchanged
- 2026-11-16 b20: refined with UNCUT (counted); pi-subagents append-mode clause cut to fit the body cap; statement unchanged
- 2026-11-16 b21: byte-cap-always-paid-components (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b22: evict-sections-and-name-them (technique) attached from a personal chat-agent repo; statement unchanged
- 2026-11-16 b22: continuation-note-not-resent-prompt (technique) attached from Symphony; statement unchanged
- 2026-11-16 b23: compress-proposed-instructions (technique) attached from DSPy; statement unchanged
- 2026-11-16 b28: refined with debug-gym (counted line); statement unchanged
- 2026-11-16 b29: refined with the Trail of Bits mutation-testing skill (counted line); statement unchanged
- 2026-11-16 b29: refined with ACON (counted line; one gloss shortened for room); statement unchanged; trim-by-what-the-next-step-used, threshold-triggered-compression (technique) and optimized-compression-kept-accuracy (evidence+) attached
- 2026-11-16 b30: skills-mostly-change-nothing and no-skills-beat-skills-untrained (evidence+) attached from Skill or Skip; statement unchanged
- 2026-11-16 b30: agents-md-delivery-flat (evidence+) attached from the two-agent context-file ablation; statement unchanged
- 2026-11-16 b30: refined with the always-loaded context curation paper (counted line; Spotify gloss shortened for room); statement unchanged
- 2026-11-16 b30: loaded-rule-value-peaks-then-falls and per-rule-compliance-falls-with-load (evidence+) attached from the always-loaded context curation paper; statement unchanged
- 2026-11-16 b30: per-step-compaction-loops (evidence-) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b30: fixed-context-tricks-vary-by-repo (evidence+) and prune-unused-tools-with-reaudit (technique) attached from TokenEconomizer; statement unchanged
- 2026-11-16 b30: always-on-memory-restated (evidence+) attached from MemUse; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: ranked-capped-search-output (technique) attached from Entire's agentic-search post; statement unchanged
- 2026-11-16 b31: refined with the ACE repo (counted line); statement unchanged
- 2026-11-16 b31: reminder-catalog-by-run-mode (technique) attached from the Letta repo; statement unchanged
- 2026-11-16 b31: frozen-capped-memory-snapshot (technique) attached from Hermes Agent; statement unchanged
- 2026-11-16 b31: per-file-context-budgets (technique) attached from OpenClaw; statement unchanged
- 2026-11-16 b32: volatile-system-prompt-broke-cache (evidence+) attached from agent-context-lab; statement unchanged
- 2026-11-16 b32: four-tool-harness-on-frontier and personal-config-tax (evidence+), first-call-context-ledger-row (technique) attached from HarnessTax; statement unchanged
- 2026-11-16 b32: hunk-to-enclosing-function-context (technique) attached from BitsAI-CR; statement unchanged
- 2026-11-16 b32: review-guidelines-mattered-most (evidence+) attached from RovoDev Code Reviewer; statement unchanged
- 2026-11-16 b32: skill-compression-cut-input (evidence+) attached from SkillReducer; statement unchanged
- 2026-11-16 b36: refined with pi-subagents-lite (counted line); empty-tool-description-rejected (evidence-) attached; two older glosses shortened for room, wording only; statement unchanged
- 2026-11-16 b36: refined with the AGENTS.md curator issue (counted line); instruction-file-edit-rules (technique) attached; statement unchanged
- 2026-11-16 b37: skill-growth-triggers-diet and scripts-summarize-logs-for-agent (techniques) attached from skill-diet; statement unchanged
- 2026-11-16 b38: print-state-only-on-change (technique) attached from shepherd-pr; statement unchanged
- 2026-11-16 b38: evidence or technique attached from mu (see b38 log); statement unchanged
- 2026-11-16 b38: scoped-hook-scan-capped-feedback (technique) attached from aislop; statement unchanged
- 2026-11-16 b39: always-loaded-token-budget (technique) attached from ctxlint; statement unchanged
- 2026-11-16 b39: refined with the KiroCrew post; statement unchanged
- 2026-11-16 b39: refined with the pi post; send-only-changed-prompt-sections (technique) attached; statement unchanged
- 2026-11-16 b41: refined with ADAS; statement unchanged
- 2026-11-16 b41: refined with the ContextCov repo; statement unchanged
- 2026-11-16 b40: refined with TestDino's harness overhead benchmark (counted line); first-call-tokens-by-harness (evidence+) and layer-on-off-trivial-probe (technique) attached; statement unchanged
- 2026-11-16 b40: refined with Osmani's agent-file audit post (overflow count line); archive-remove-smoke-test-config (technique) and context-file-smells-lint-leakage (evidence+) attached; statement unchanged
- 2026-11-16 b42: refined with TraceLab (counted line); statement unchanged
- 2026-11-16 f-b36: Stripe line gets back 'as the agent walks the tree' and the 2610-11007 gloss its 'under dilution' condition and 'without limit' (verifier b36, log 4867: both were cut for room); statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 3 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: evidence attached from Lessons Outlive Their Failures; statement unchanged
- 2026-11-16 b43: refined with the fold-subagents post; sort-prompt-lines-five-ways attached; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code hooks reference; statement unchanged
- 2026-11-16 f-b40: entry from testdino-com-blog-harness-overhead-benchmark removed (verifier b40, log 5774): not gating on a release-moved quantity is not an instance of this idea; statement unchanged
- 2026-11-16 b48: refined with HumanLayer's CLAUDE.md post; statement unchanged
- 2026-11-16 b48: refined with HumanLayer's CLAUDE.md post (uniform neglect); statement unchanged
- 2026-11-16 b48: refined with HumanLayer's CLAUDE.md post (the authors' own file grew); statement unchanged
- 2026-11-16 b53: refined with Breunig's context-engineering post; statement unchanged
- 2026-11-16 b53: refined with Breunig's six context fixes; statement unchanged
- 2026-11-16 b53: refined with Breunig's caveat on pruning; statement unchanged
- 2026-11-16 b53: refined with context-mode; statement unchanged
