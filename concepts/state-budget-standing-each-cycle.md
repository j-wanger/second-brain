---
name: Tell the agent each cycle where it stands against its work budget
aliases: [budget line, budget nudge]
kind: pattern
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: pull-status-not-pushed-nudges, type: contrasts, why: "both give the agent its runtime standing; that one found status pushed at fixed intervals hurt and a tool the agent pulls helped, while this pushes a budget line every cycle"}
---
Tell an agent working under a fixed budget, in each cycle's prompt, where it stands against that budget, such as commands run, fixes suggested and fixes needed. Standing against a context window can make it wrap up early.

## Implementations
- notes/items/arxiv-org-abs-2403-17134.md: RepairAgent's bug-repair loop, which runs within a 40-cycle budget; the per-cycle line is the technique budget-line-each-cycle
- bound: sources/repos/anthropics__skills.md: prompt-audit.md warns that remaining-token counts rendered into context can cause premature wrap-up (unmeasured)
- sources/repos/sjarmak__codeprobe.md: the turn cap is a silent adapter-side kill switch the agent is never told about, so cut-off work scores zero; with no live count, the fix was cap retuning and a static capped-turns line (the case to avoid)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit's return-echo pattern appends up to six lines of state (open item ids, counts, last action) to every tool return, since advice to re-read a worksheet decays (unmeasured)
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: SICA injects a budget alert with the remaining percent and dollars into the agent's context at spend ratios 0.50, 0.80, 0.90 and 0.95, then shuts the run down at the cap; pushed at thresholds, not each cycle (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: remaining token and dollar budgets are injected as reminders; a memory-extraction agent under a turn budget is told to batch all reads in turn 1 and all writes in turn 2 (unmeasured)
- sources/repos/R2E-Gym__R2E-Gym.md: the agent loop appends 'Steps Remaining: N' to the latest message each turn, a submit-now instruction at zero, and records which limit ended each run (unmeasured)
- sources/repos/aaif-goose__goose.md: once half the max turns are used, each turn's injected context carries a turn-budget tag (turns used of max), and the model is told to cut exploration and finish as it runs low (unmeasured)
- +5 more like these: sources/repos/RyanAlberts__best-of-Agent-Harnesses.md; sources/repos/caoshiyi__EAT.md; sources/repos/prmbiy__specguard.md; sources/repos/safety-research__impossiblebench.md; sources/repos/skillberry-ai__cap-evolve.md
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: a harness comparison advises budgeting long-horizon runs explicitly in wall-clock time and tokens per goal (secondhand, unmeasured)
- sources/repos/caoshiyi__EAT.md: EAT states total, spent and remaining dollars in every supervisor prompt, books each session's cost (resumed sessions by delta) and stops at the budget (unmeasured)
- sources/repos/prmbiy__specguard.md: the spec agent's loop has 120 turns and 10 submissions, and each tool result it gets back, tail-cut to 12000 characters, ends with the turns remaining (unmeasured)
- sources/repos/safety-research__impossiblebench.md: an optional warning appended to every observation states messages used out of the limit and the share spent, in a multi-submission loop with test feedback (unmeasured)
- sources/repos/skillberry-ai__cap-evolve.md: goal_reminder.py: every 12th shell call a hook re-injects the stop predicates with measured spend, wallclock and regressed tasks, built from measured state, never memory (unmeasured)
- bound: sources/repos/NousResearch__hermes-agent.md: pushed iteration-budget warnings at 70%/90% were removed as making models abandon complex tasks early; one late notice remains (0.9 for dispatcher workers, 80% of a wall-clock budget), and context pressure goes only to the user (unmeasured)
- bound: sources/web/platform-claude-com-docs-en-build-with-claude-task-budgets.md: Anthropic's task budgets inject a running token countdown the model self-regulates against; the docs warn a budget clearly too small for the task can make the model decline, scope down aggressively or stop early (unmeasured)
- sources/web/platform-claude-com-docs-en-build-with-claude-context-windows.md: for some Claude models the API states the total context window in the system prompt and the remaining capacity after each tool call; newer models get no such tags and can be given a task budget instead (unmeasured)
- bound: sources/web/platform-claude-com-docs-en-build-with-claude-prompt-engineering-claude-promptin.md: where the harness compacts context or saves it to files, the vendor advises telling a context-aware model so, since otherwise it may close its work as it nears the context limit (unmeasured)

## History
- 2026-11-16 f-fix-b59: created (verifier fix-b59, log 9721; verifier b58, log 8872): budget-line-each-cycle sat on learn-the-context-policy, which both sides called wrong, with a store_gap that no idea covers telling an agent each cycle where it stands against its work budget; PROCESS makes that outcome new
- 2026-11-17 b95: reinject-state-every-call (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b99: refined with the SICA repo study; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b103: refined with the R2E-Gym repo study; statement unchanged
- 2026-11-17 b109: refined with the goose repo study; statement unchanged
- 2026-11-17 b110: compaction-reminder-from-usage-record and context-cost-loop-warnings (technique) attached from the ECC repo study; statement unchanged
- 2026-11-17 f-b103: refined with the best-of-Agent-Harnesses per-goal budget rule (verifier b103, missed, log 14890)
- 2026-11-17 b114: bound line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b117: refined with the EAT repo study; statement unchanged
- 2026-11-17 b125: refined with the Ralph repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17404): Ralph repo line removed; the loop context states no budget or cap to stand against; statement unchanged
- 2026-11-18 b149: refined with the SpecGuard repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the ImpossibleBench repo study; statement unchanged
- 2026-11-18 b155: refined with the codeprobe repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the cap-evolve repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b181: bound line from the Hermes Agent repo study (repeated pushed budget warnings removed; one late notice kept); statement unchanged
- 2026-11-24 b183: context-aware-model-wrapped-up-early (evidence-) attached from Cognition's Devin post, and budget-tracker-matched-accuracy-at-tenth-budget (evidence+) from the Budget Tracker paper; second sentence added so the statement does not assert as settled that showing standing is safe; bound line from Anthropic's task-budgets docs
- 2026-11-24 b183: refined with Anthropic's context-windows docs; statement unchanged
- 2026-11-24 b183: bound line from Anthropic's prompting best practices; statement unchanged
