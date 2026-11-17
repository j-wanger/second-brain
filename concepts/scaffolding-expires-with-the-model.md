---
name: Harness aids expire as models change
aliases: [model-gated scaffolding, remove what the model outgrew]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: judge-harness-changes-on-weaker-models, type: overlaps, why: "shared: a harness aid's effect depends on model strength; differs: this one removes aids a stronger model no longer needs, that one picks which models reveal an aid's effect"}
  - {to: exceptions-retire-by-check, type: overlaps, why: "shared: an aid or exception is removed once the failure it answers stops; differs: that idea covers any exception list with a code-checked exit"}
  - {to: note-is-a-bet, type: borrows_from, why: each aid is a bet on a failure; it is retired when that failure stops showing}
  - {to: ablation-ladder, type: supports, why: removing one aid at a time is a ladder run downward}
  - {to: record-why-each-instruction-exists, type: overlaps, why: "shared: record the failure behind each aid or instruction and retire it once that failure stops; differs: that one keeps reasons where maintainers, not the agent, see them and tests recurrence"}
  - {to: dont-prescribe-the-investigation, type: overlaps, why: "shared: harness structure can hold a model below what it reaches alone; differs: this idea retires aids per model once their failure stops, that one says prescribed procedure underperforms free investigation for the current model"}
---
An aid added for one model's weakness, such as a periodic reminder or a forced tool, can constrain a stronger model. Record the failure and model each aid addresses, and remove it per model once that failure stops.

## Implementations
- notes/items/claude-com-blog-seeing-like-an-agent.md: Claude Code injected a todo reminder every 5 turns for forgetful models; later models read it as an order, so todo tools were removed on newer models behind an escape flag
- notes/items/forum-cursor-com-t-what-do-you-think-about-cursor-removing-the-codebase-indexing.md: Cursor removed semantic search once models used grep well, then asked users for request IDs where work got worse, to decide whether it must come back (unmeasured)
- bound: notes/items/forum-cursor-com-t-what-do-you-think-about-cursor-removing-the-codebase-indexing.md: the removal also dropped a search-only ignore layer users relied on and left grep as the only path, which ran at 100% CPU on one platform; check unofficial uses and keep safety checks on the remaining path (unmeasured)
- bound: notes/items/vercel-com-blog-we-removed-80-percent-of-our-agents-tools.md: safety came from the sandbox, not the cut tools; keep the isolation layer (unmeasured)
- bound: notes/items/doi-org-10-1001-jama-1983-03330370053031.md: zero hits in n chances still allows a rate near 3/n, so a guard against an irreversible event is not removed for catching nothing (unmeasured)
- notes/items/vercel-com-blog-we-removed-80-percent-of-our-agents-tools.md: d0 cut tools that made thinking choices (plan, join finding, a syntax pre-check the database already did), since each model update meant re-calibrating them; it kept tools that act (unmeasured)
- notes/items/gh-jameskomo-config-drift-checker.md: keep the check as tripwire
- notes/items/arxiv-org-abs-2603-29919.md: obsolete rules
- +4 more like these: notes/items/arxiv-org-abs-2607-10113.md (weaker backbones gain more; graded C, suggestive only); notes/items/arxiv-org-abs-2611-03434.md; notes/items/arxiv-org-abs-2605-10039.md (rule-file compliance 12.8 points apart across models); notes/items/anthropic-com-engineering-harness-design-long-running-apps.md (every harness part encodes an assumption about what the model cannot do alone, so test each by removing it when the model changes (unmeasured))
- notes/items/arxiv-org-abs-2610-32578.md: asks whether a lesson in the harness still does anything after a model upgrade, and retires lessons that no longer move outcomes
- notes/items/arxiv-org-abs-2610-32578.md: two replays never reached their trigger, so 'did not recur' said nothing about those rules; confirm the trigger was exercised first (unmeasured)
- notes/items/gh-cyrusagents-cyrus.md: Cyrus removed fixed issue classification, subroutines and a four-retry structured-output loop for five plain skills and one stop hook (unmeasured)
- notes/items/news-ycombinator-com-item-id-50366117.md: many people moved back to defaults as models improved; the top answer dropped all skills and set effort to medium (self-reports)
- notes/items/arxiv-org-abs-2405-15793.md: the authors' current default drops the windowed viewer and lint editor for bash plus a string-replace editor (inferred: the gain moved into the model)
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: the vendor retires advice for newer models: ALL CAPS emphasis causes over-application, "loop until done" causes over-work, "think harder" gives way to an effort setting (vendor judgement, unmeasured)
- notes/items/arxiv-org-abs-2609-20804.md: harness complexity (context management, planning, rich tools) was weighed against model strength and context budget (results held as managed-context-gain-shrinks-with-window, planning-tool-helped-weak-model-only and full-tools-helped-small-bash-won-large)
- notes/items/gh-langchain-ai-deepagents.md: version 0.7.0 turned the todo planning tool off by default; the changelog does not say why (unmeasured)
- notes/items/newsletter-pragmaticengineer-com-p-building-claude-code-with-boris-cherny.md: Claude Code keeps a thin client where the model does most of the work, so each model upgrade improves the product without client changes (unmeasured)
- notes/items/anthropic-com-engineering-managed-agents.md: Managed Agents aims for interfaces that outlast any one harness, since each harness part encodes an assumption about what the model cannot do, and those assumptions go stale (unmeasured)
- notes/items/gh-huangd1999-agentcoder.md: AgentCoder hard-codes its freeze threshold at 3 of 10 from one model's measured test accuracy; avoid thresholds tuned to one model (unmeasured)
- notes/items/ampcode-com-news-todos-are-done.md: Amp removed its TODO-list tool because a newer model tracked its own work in one thread, and cut grep and glob since the model used the shell well (unmeasured)
- bound: notes/items/ampcode-com-news-todos-are-done.md: a cut justified within one thread says nothing about state that must survive a compaction, session or another agent; that state should come from a tool computed from records (inferred, untested)
- notes/items/peterp-me-articles-personal-software-factories-are-a-waste-of-time.md: an opinion post argues labs ship model and product together, so a homegrown harness layer gets superseded; the note proposes asking per part whether the host now ships it, and deleting ours (unmeasured)
- notes/items/peterp-me-articles-personal-software-factories-are-a-waste-of-time.md: a commenter names skill folders the next model could infer; the note keeps a no-skill arm and re-runs against it whenever the pinned model moves (unmeasured)
- sources/repos/Aider-AI__aider.md: aider keeps per-model flags that add a must-fully-implement reminder for lazy models and a stay-in-scope reminder for overeager ones (unmeasured)
- sources/repos/KenSuh__open-agent-harness.md: the README warns that rules and skills which helped an older model can hold a newer one back, and outdated skills can make results worse (unmeasured)
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent added a str_replace_editor tool for Kimi-K2 only, recording that this model struggled to edit files through bash (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a lean context-management prompt tells the model not to wrap up or hand off early from a sense of having used many tokens, since compaction handles long sessions (unmeasured)
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: advises thin harnesses that expose what the model cannot do for itself (compaction, a persistent REPL, sub-agents), dropping imposed procedure, and expects the right harness to shrink as models improve (secondhand, unmeasured)
- sources/repos/SWE-agent__mini-swe-agent.md: the SWE-agent team's minimal agent drops the special tools and interfaces of 2024 for bash only, saying more capable models no longer need them, and suggests it for fine-tuning to avoid overfitting one scaffold (unmeasured)

## History
- 2026-11-16 b5: created from "Seeing like an agent"; no hub's problem fits (closest context-budget); proposal scaffolding-outlives-its-model
- 2026-11-16 b6: harness-gains-transfer-across-models (evidence-) and harness-tuning-fails-to-transfer (evidence+) attached; statement unchanged
- 2026-11-16 f5: measured support added from the factorial rule-file study (miss found by verifier b5)
- 2026-11-16 b7: refined with the Cursor forum thread; statement unchanged; remove first, then collect concrete misses
- 2026-11-16 b7: bounded with the Cursor forum thread; statement unchanged
- 2026-11-16 b7: model-scaffold-interaction attached (SWE-bench convergence audit); statement unchanged
- 2026-11-16 b8: overlaps relation to exceptions-retire-by-check (Bun's flaky-tests list); statement unchanged
- 2026-11-16 b9: prompt-cuts-reverse-on-hard-tasks (evidence-) attached from g-harness-evals; statement unchanged
- 2026-11-16 b11: memory-strategy-ranking-flips-by-model attached (MemDelta); statement unchanged
- 2026-11-16 b12: refined and bounded with Vercel's tool-removal post; fewer-tools-same-model-faster attached; statement unchanged
- 2026-11-16 b12: bounded with the zero-numerators paper; statement unchanged
- 2026-11-16 b13: multi-agent-gain-ends-at-capability and multi-agent-helped-only-weak-model (evidence+) attached from the agent-scaling study; statement unchanged
- 2026-11-16 b13: critic-flips-below-random-on-new-model (evidence+) attached; statement unchanged
- 2026-11-16 b14: weak-model-ignored-loaded-prose (evidence+) attached from codemyrules; statement unchanged
- 2026-11-16 b14: lint-feedback-hurt-open-models (evidence+) attached from Commit0; statement unchanged
- 2026-11-16 f-b14: lint-feedback-hurt-open-models detached (verifier b14: the aid hurt the weaker model, not a stronger one, so it does not support the idea); statement unchanged
- 2026-11-16 b18: harness-and-policy-gains-compound (evidence+) attached from Self-HPO; statement unchanged
- 2026-11-16 b30: refined with the skill-library lifecycle survey; Claude Code gloss shortened for room (some detail cut); statement unchanged
- 2026-11-16 b30: forced-semantic-tool-hurt (evidence+) attached from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b30: loaded-description-replaced-looking (evidence+) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b32: refined with SkillReducer; statement unchanged
- 2026-11-16 b34: Implementations line from CLEO; the list passed 8 lines, so the skill-library line joined the overflow count; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b37: refined with config-drift-checker (counted line); no-plugin-arm-flags-model-defaults (technique) and instruction-mutants-mostly-missed (evidence+) attached; statement unchanged
- 2026-11-16 f-b32: 2607-10113 counted entry gets back '(graded C, suggestive only)' (verifier b32, log 4323: moving it into the count dropped its evidence-strength qualifier); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: refined with the pi post; statement unchanged
- 2026-11-16 b40: system-prompt-cut-no-measurable-loss (evidence+) attached from Osmani's agent-file audit post; statement unchanged
- 2026-11-16 f-m-b35: Vercel d0 entry unfolded back to its full line (verifier m-b35, log 5390); config-drift-checker and 2603-29919 entries written out as full lines with glosses unchanged so the counted line sits past the first 8; count +6 to +3; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: refined with Lessons Outlive Their Failures; rule-text-grew-add-only, replayed-lessons-mostly-inert, replay-rule-absent-vs-present and lesson-register-with-retest-date attached; statement unchanged
- 2026-11-16 b45: Implementations line from the Cyrus study
- 2026-11-16 f-b39: line from mariozechner-at-posts-2025-11-30-pi-coding-agent.md removed (verifier b39, log 5503): pi's reversals added features as conditions changed, not an aid removed once a model outgrew it; statement unchanged
- 2026-11-16 b48: refined with the HN agentic-setup thread; statement unchanged
- 2026-11-16 b49: Implementations line from Anthropic's long-running harness post; statement unchanged
- 2026-11-16 b49: Implementations line, context-anxiety-changed-by-model and harness-removal-kept-planner from Anthropic's harness-design post; statement unchanged
- 2026-11-16 b49: Implementations line from SWE-agent; statement unchanged
- 2026-11-16 f-b49: effective-harnesses count entry removed, +5 to +4 (verifier b49, log 7229): held as a Sources line on harness-removal-kept-planner; statement unchanged
- 2026-11-16 b58: refined with the Claude Code best practices page; statement unchanged
- 2026-11-16 b59: refined with the harness design study; statement unchanged
- 2026-11-16 b60: refined with Deep Agents; statement unchanged
- 2026-11-16 b61: refined with the Pragmatic Engineer interview on building Claude Code; statement unchanged
- 2026-11-16 b61: overlaps relation added to dont-prescribe-the-investigation (arXiv 2610.35767); statement unchanged
- 2026-11-16 b64: Implementations line and compensates-for-line-per-guard (technique) from Anthropic's Managed Agents post; statement unchanged
- 2026-11-16 f-b59: arXiv 2609.20804 Implementations line keeps only the design framing (verifier b59, log 9089): its result clause restated three attached findings, storing them twice
- 2026-11-16 f-b61: overlaps relation to record-why-each-instruction-exists (verifier b61, log 9413); statement unchanged
- 2026-11-17 b70: refined with the AgentCoder repo; statement unchanged
- 2026-11-17 b72: fix-cards-raised-every-backbone (evidence+) attached from MemGovern; statement unchanged
- 2026-11-17 b74: terminal-only-tools-cost-by-model and complexity-law-gap-shrinks-claimed (evidence+) and controlled-study-rejected-gap-shrinks (evidence-) attached from Lita; the two conflict; statement unchanged, since 'can constrain' does not assert the gap shrinks
- 2026-11-17 b74: frontier-models-rarely-loop attached as evidence+ from SWE-Protege; statement unchanged
- 2026-11-17 b82: refined and bounded with Amp's TODOs-are-done post; cut-names-return-trigger (technique) attached; statement unchanged
- 2026-11-17 b83: refined with the personal-software-factories post; statement unchanged
- 2026-11-17 b87: refined with the aider repo note; statement unchanged
- 2026-11-17 b97: refined with open-agent-harness; statement unchanged
- 2026-11-17 b98: refined with the PerfAgent repo study; statement unchanged
- 2026-11-17 b100: overlaps relation to judge-harness-changes-on-weaker-models added (Hermes Agent repo study); statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b103: refined with the best-of-Agent-Harnesses repo study; statement unchanged
- 2026-11-17 b104: refined with the mini-swe-agent repo study; statement unchanged
