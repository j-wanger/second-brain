---
repo: obra__superpowers
url: https://github.com/obra/superpowers
commit: 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
studied: 2026-11-16
files_read: [README.md, hooks/session-start, skills/subagent-driven-development/SKILL.md, skills/subagent-driven-development/scripts/task-brief, skills/writing-skills/SKILL.md, skills/writing-skills/references/persuasion-principles.md, docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md, docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md, docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md, docs/superpowers/specs/2026-07-30-codex-efficiency-fixes-design.md, RELEASE-NOTES.md, docs/testing.md, docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md, docs/superpowers/specs/2026-07-15-sdd-fix-loop-redesign-design.md, docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace.md, docs/superpowers/specs/2026-05-06-lift-drill-into-evals-design.md, docs/superpowers/specs/2026-08-27-diagnosing-superpowers-design.md, docs/superpowers/specs/2026-10-05-brainstorming-rebuild-design.md, docs/superpowers/specs/2026-01-22-document-review-system-design.md, docs/plans/2025-11-28-skills-improvements-from-user-feedback.md, skills/diagnosing-superpowers/SKILL.md, skills/diagnosing-superpowers/references/context-safety.md, skills/diagnosing-superpowers/prompts/analyst-common.md, skills/diagnosing-superpowers/prompts/scrub-audit.md, skills/brainstorming/builder-check-prompt.md, skills/subagent-driven-development/references/fix-loop.md, skills/subagent-driven-development/references/batching.md, skills/subagent-driven-development/re-review-prompt.md, skills/subagent-driven-development/implementer-prompt.md, skills/executing-plans/scripts/task-done, skills/writing-skills/references/CLAUDE_MD_TESTING.md, skills/writing-skills/references/discovery.md, skills/writing-skills/references/bulletproofing.md, tests/skill-size/test-skill-size.sh, tests/claude-code/analyze-token-usage.py]
deepened: 2026-11-16
---
A cross-harness library of skills (prompt documents plus small scripts) that imposes a development methodology on coding agents: brainstorm, plan, execute with a fresh subagent per task and per-task review; its design specs record measured eval campaigns on how skill wording and model tiering change agent behavior.

## Items

### 1. finding: Prohibition phrasing backfires for composition: "don't restate the brief" gave 4.4 re-typed spec values, worse than no guidance (3.6); a positive recipe gave 3.0 with zero variance; adding a nuance clause gave 3.8. A discrete prohibition held (0/5 violations vs 3/5 control).
file: `docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md`
> Micro-tests on 2026-06-10 (opus, 5 reps per phrasing, programmatic scoring;
> harness described below) measured how guidance phrasing changes what a
> controller composes:
file: `docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md`
> | Dispatch composition ("don't restate the brief") | prohibition | **4.4** spec values re-typed — *worse than no guidance* (3.6) |
> | Dispatch composition | positive recipe ("your dispatch should contain: (1)…(5)") | **3.0, zero variance** — adopted |
> | Dispatch composition | recipe + nuance clause ("quote only the fragment…") | 3.8, noisy — nuance dilutes recipes |
> | Test-rerun directive ("do not ask reviewer to re-run tests") | prohibition | **0/5 violations** — works fine (control: 3/5) |
limits: opus only, 5 reps per phrasing, programmatic scoring; one micro-test campaign on one day.

### 2. idea: Classify the baseline failure before writing agent guidance: rule-breaking under pressure needs prohibition plus rationalization tables, wrong output shape needs a positive recipe, omissions need a required slot in the template, conditional behavior needs an observable predicate; avoid nuance clauses.
file: `skills/writing-skills/SKILL.md`
> | Skips/violates a rule under pressure (knows better, does it anyway) | Prohibition + rationalization table + red flags (see references/bulletproofing.md) | Soft guidance ("prefer...", "consider...") |
> | Complies, but output has the wrong shape (bloated prompt, buried verdict, restated spec) | Positive recipe or contract: state what the output IS — its parts, in order | Prohibition list ("don't restate", "never narrate") |
> | Omits a required element from something they already produce | Structural: REQUIRED field or slot in the template they fill in | Prose reminders near the template |
> | Behavior should depend on a condition | Conditional keyed to an observable predicate ("if the brief exists, reference it") | Unconditional rule + exemption clauses |

### 3. idea: Test agent instructions like code: run a pressure scenario on a subagent without the guidance first (RED), record its verbatim rationalizations, write guidance, then re-run and close new loopholes.
file: `skills/writing-skills/SKILL.md`
> You write test cases (pressure scenarios with subagents), watch them fail (baseline behavior), write the skill (documentation), watch tests pass (agents comply), and refactor (close loopholes).
file: `skills/writing-skills/SKILL.md`
> Run pressure scenario with subagent WITHOUT the skill. Document exact behavior:

### 4. finding: Moving review judgment to cheaper models failed: with a sonnet controller the planted defect shipped in 4/5 runs; forced-haiku task reviewers flagged 0 of 10 planted defects at correct severity, failing by advocating for defects.
file: `docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md`
> planted-defect battery failed decisively: under a sonnet controller the
> per-task quality gate collapsed into plan-compliance advocacy ("no
> assertion, as required" listed under Strengths), the defect shipped in
> 4/5 runs (deterministic check), and only the tier-pinned opus final
> reviewer ever caught it — while the same sonnet-tier reviewers under an
> opus controller flagged it 5/5.
file: `docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md`
> forced-haiku task reviewers: 2 pass / 1 indeterminate / 2 fail (baseline
> 5/5); per-task haiku cleanly flagged 0 of 10 planted defects at correct
> severity — 1 found-but-downgraded with the exact prohibited rationale,
> 9 missed or rationalized (DRY praised as YAGNI; assert-nothing test
> called plan-compliant).
limits: N=5 runs per gate on one project (go-fractals, ~$13/run); opus baseline for escalation was 2/2; rungs pre-registered to die on quality regression.

### 5. idea: Cheapen mechanics, never judgment: a cost cut may move only deterministic or cheaply verifiable decisions to a cheaper model; judgment points stay at the top tier or with the human, because judgment failures are rare and invisible to pass/fail gates.
file: `docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md`
> **Cheapen mechanics, never judgment.** Every rung must enumerate which
> decisions it moves to a cheaper model and show each is *mechanical* —
> deterministic, scriptable, or cheaply verifiable after the fact.
file: `docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md`
> acceptance evidence — judgment failures are rare-event, high-blast-radius,
> and largely invisible to pass/fail gates, which is why every tier change

### 6. finding: Cost anatomy of one subagent-driven plan run (~$13): the opus controller costs ~6-7 dollars over ~150 turns with 46% thinking/narration; implementers ~5-6; task reviewers ~1-1.5; review-loop count (2-4 per run) is the largest variance.
file: `docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md`
> | Controller (session model, opus) | ~6-7 | ~150 turns × resident context; prompt-immune turn floor (46% thinking/narration) |
> | Implementers (sonnet, 10-13 dispatches) | ~5-6 | the actual work; ~25 turns each; ~13 pre-edit exploration calls each |
> | Task reviewers (sonnet, 10) | ~1-1.5 | 3-9 turns each with package |
file: `docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md`
> Review-loop count (2-4 per run) is the biggest run-to-run cost variance;
> loops are mostly caused by plan ambiguity the implementer resolved wrongly.
limits: one project (go-fractals), final 2026-06-10 config; figures approximate.

### 7. finding: Resume after compaction: 25/25 baseline reps refused to adopt a stale foreign progress ledger but spent a mean 9.0 tool calls on forensics; with plan-scoped ledgers and an identity first line all 5 resolved structurally, though calls did not drop (9.6).
file: `docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md`
> **25/25 controller reps refused to treat a ledger as license to skip
> work.**
file: `docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md`
> | RED probe | compaction-resume | released | 7 / 13 / 9 / 10 / 6 | 9.0 |
> | S1 GREEN | compaction-resume | this branch | 9 / 11 / 9 / 7 / 12 | 9.6 |
file: `docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md`
> Read this table honestly: the raw tool-call count did **not** drop (9.6 vs
> 9.0).
limits: 5 fresh sonnet subagents per arm, hand-scored; hypothesized failure did not reproduce, change shipped on structural grounds; GREEN fixture carried more stale material than the probe; tool_uses is a coarse proxy.

### 8. finding: On Codex, 9/9 depth-2 subagent spawns across 4 corpora were implementer-issued reviewers duplicating the controller's review, because "self-review" in the worker prompt was reified into a reviewer subagent.
file: `docs/superpowers/specs/2026-07-30-codex-efficiency-fixes-design.md`
> **Evidence:** 9/9 depth-2 spawns across 4 corpora were implementer-issued
> reviewers; all 9 were same-task duplicates of the review the controller
> dispatches anyway. The dispatch contract never says review is not the
> worker's job; "self-review" in the implementer prompt gets reified into a
> reviewer subagent on harnesses where children can spawn (Codex).
limits: none stated beyond 4 corpora; Codex harness only.

### 9. finding: Codex re-reads SKILL.md about 500 times per long session, so skill prose length is a recurring cost and ties between phrasings go to the shorter one.
file: `docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md`
> 5. **Ties go to the shorter phrasing.** Codex re-reads SKILL.md ~500× per
>    long session (measured 2026-06-10); prose length is a real cost.
limits: none stated.

### 10. technique: A script extracts one task's text from the plan into a per-plan workspace file the implementer reads, so task text never passes through the controller's context; a fresh subagent per task gets only curated context.
file: `skills/subagent-driven-development/scripts/task-brief`
> # Extract one task's full text from an implementation plan into a file the
> # implementer reads in one call, so the task text never has to be pasted
> # through the controller's context.
file: `skills/subagent-driven-development/SKILL.md`
> **Why subagents:** You delegate tasks to specialized agents with isolated context. By precisely crafting their instructions and context, you ensure they stay focused and succeed at their task. They should never inherit your session's context or history — you construct exactly what they need. This also preserves your own context for coordination work.

### 11. technique: A SessionStart hook injects the full text of the bootstrap skill as additional context wrapped in an EXTREMELY_IMPORTANT tag, so the agent knows to load other skills on demand.
file: `hooks/session-start`
> session_context="<EXTREMELY_IMPORTANT>\nYou have superpowers.\n\n**Below is the full content of your 'superpowers:using-superpowers' skill - your introduction to using skills. For all other skills, use the 'Skill' tool:**\n\n${using_superpowers_escaped}\n</EXTREMELY_IMPORTANT>"

### 12. instance: Autonomous execution decides instead of stalling: the controller records each ruling with its reason and cost-if-wrong in a ledger and stops only for four named classes (irreversible, security-sensitive, external side effect, hopelessly broken plan) (unmeasured).
file: `skills/subagent-driven-development/SKILL.md`
> judgment settles what neither answers. Record every decision in the ledger as
> `Ruling: <what you decided> — <why> — <what it costs if wrong>`, and keep
> going.

### 13. finding: Cited external study (Meincke et al. 2025): persuasion principles raised LLM compliance from 33% to 72% over N=28,000 conversations; the repo uses it to justify authority and commitment language in skills.
file: `skills/writing-skills/references/persuasion-principles.md`
> **Research foundation:** Meincke et al. (2025) tested 7 persuasion principles with N=28,000 AI conversations. Persuasion techniques more than doubled compliance rates (33% → 72%, p < .001).
limits: external study, not measured in this repo; model and setup not stated in the repo.

### 14. finding: Merging per-task spec and quality reviewers into one reviewer (one diff read, two verdicts) took go-fractals to 47.5 min / 15.7M tokens / $13.55, blind-judged 9/10 vs baseline 7/10; the frozen config reached -32% time, -37% tokens, -27% dollars.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
> - **Iteration 2:** per-task spec and quality reviews merged into one
>   `task-reviewer-prompt.md` (one reviewer, one reading of the diff, two
>   verdicts; one fix dispatch addresses both kinds of findings); implementers
>   run the focused test while iterating, full suite once before commit.
>   Result (go-fractals): 47.5 min / 15.7M / $13.55 — beat baseline on every
>   axis, blind-judged 9/10 vs baseline 7/10.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
> - **Final frozen config (e355795), all five scenarios pass:** go-fractals
>   44.4 min / 13.4M / $11.67 (-32% time, -37% tokens, -27% dollars vs
>   baseline); svelte-todo 62.8 / 19.7M / $15.76 (-21% / -28% / -25%);
limits: single runs per config on go-fractals and svelte-todo; a later same-config re-run showed large run-to-run variance (item 15), after which the authors report ranges.

### 15. finding: Identical prompts re-run gave 44.4 to 57.1 min and reviewer escape-hatch tool calls swung 1.0 to 6.3 per review, so the authors switched to ranges; across 8 same-design runs the worst draw still beat baseline, typical savings ~20-25%.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
> A same-config re-run exposed run-to-run variance (44.4→57.1 min on
> identical prompts; reviewer escape-hatch appetite swung 1.0→6.3 tool
> calls/review), so all subsequent claims use ranges. Five parallel
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
>   $20.98); planted-defect pass / $2.77. Across all 8 same-design fractals
>   runs: 44.4-57.1 min / 13.4-20.0M / $11.67-14.84 — the worst draw beats
>   baseline on every axis; typical mid-band savings ~20-25%.
limits: 8 runs on one project (go-fractals); background-dispatch benefit stated to sit below a ±6 min noise floor.

### 16. finding: A reviewer prompt framed as a merge-readiness review licensed branch-scale work on one-task diffs: 7/8 quality reviewers ran repo-wide greps and cost 4-8x spec reviewers, whose "Only read files in this diff" guard kept them to 6-16 tool calls.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
> - In the sen-core-v2 session, 7/8 quality reviewers ran repo-wide greps; the most expensive ran 50+ Bash commands over ~200 seconds. Across both sessions, quality reviewers cost 4-8× what spec reviewers cost on the same tasks.
> - Spec reviewers, whose prompt contains "Only read files in this diff. Do not crawl the broader codebase," stayed tight: 6-16 tool calls, 14-65 seconds.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
> 1. **The per-task quality prompt inherits a merge-readiness review.** `code-quality-reviewer-prompt.md` delegates to `requesting-code-review/code-reviewer.md`, which asks about architecture, scalability, security, production readiness, and ends with "Ready to merge?" That frame licenses branch-level breadth on a one-task diff. The spec prompt's diff-scope guard was never carried over.
limits: two real local sessions; the field report that first flagged it had numbers that "could not be verified".

### 17. finding: Optional or prose-only guidance is not adopted by an orchestrating agent: controllers pasted the diff in 2 of 22 dispatches when optional; prose model guidance decayed so 17 dispatches inherited opus (+$5), and one run put all 26 reviewers on the top tier; fixes were a REQUIRED model slot and diffs handed over as files.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
>   flat; controllers pasted the diff in only 2 of 22 review dispatches when
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
> - **Adopted:** final-review package (final reviewer 33→6 turns at
>   controller-model prices); REQUIRED `model:` line in both templates
>   (prose guidance decayed mid-session once, inheriting opus for 17
>   dispatches, +$5); task-brief + report files (`scripts/task-brief`;
file: `RELEASE-NOTES.md`
> - **Every dispatch states its model.** Left to choose, controllers stopped naming a model at all — and an unnamed model quietly inherits the session's most expensive one, so one run put all 26 of its reviewers on the top tier. The templates now require a model, with guidance that reaches for cheaper tiers when the work allows.
limits: go-fractals eval runs and transcript mining of real sessions; counts per run, not aggregated.

### 18. finding: Without durable progress, real sessions re-dispatched whole completed task sequences after compaction: 269 dispatches for ~22 tasks, which motivated a progress ledger on disk.
file: `docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md`
>   fidelity anchor, modest context savings); progress ledger in
>   `<git-dir>/sdd/progress.md` (real sessions re-dispatched entire
>   completed task sequences after compaction — 269 dispatches for ~22
>   tasks); omnibus final fixer (a real session's per-finding fix wave cost
limits: transcript mining of real local sessions; number of sessions not stated.

### 19. finding: After compaction Claude Code re-attaches each skill cut at 20,000 characters; one session lost the skill's five-round fix limit and ran 18 fix rounds on one task. Rarely-needed content was moved to references/ read from disk at the step that needs it.
file: `RELEASE-NOTES.md`
> After a compaction, Claude Code re-attaches each skill cut off at 20,000 characters, so anything past that point is gone for the rest of the session. In one reported session, subagent-driven development lost its five-round limit and ran 18 fix rounds on one task. Thanks @dan-1492 for the report. (#2481)
limits: one reported session.

### 20. technique: A test fails the build when any SKILL.md reaches 20,000 bytes (measured in bytes, stricter than characters), the size at which post-compaction re-attachment truncates it.
file: `tests/skill-size/test-skill-size.sh`
> # After a compaction, Claude Code re-attaches each invoked skill truncated to
> # 20,000 characters (#2481). Anything past the cut is gone from the agent's
> # context for the rest of the session unless it re-reads the file. Content a
> # skill only needs sometimes belongs in references/, where the agent reads it
> # fresh from disk at the step that needs it.
file: `tests/skill-size/test-skill-size.sh`
> LIMIT=20000

### 21. idea: Make review-fix loops convergent: resume the original implementer (it holds the task context), scope each re-review to the open findings plus the fix diff, cap at five rounds (three resumes, then two fresh dispatches on a more capable model), and let the orchestrator adjudicate only at the cap.
file: `docs/superpowers/specs/2026-07-15-sdd-fix-loop-redesign-design.md`
> | 2 | Re-reviews are scoped to the findings. | Fresh full reviews each round are the churn engine. Scoped re-reviews make the loop structurally convergent; the final whole-branch review remains the broad safety net. |
> | 3 | Circuit breaker at five fix rounds: three resumes, then two fresh dispatches on a more capable model. | Jesse's call. A loop that survives three resumes usually means the implementer cannot see its own problem — the fresh capable dispatch de-anchors and capability-bumps in one move. |
file: `skills/subagent-driven-development/references/fix-loop.md`
> Adjudicate only at the cap. Adjudicating earlier to end a loop is
> pre-judging with a different name. Every adjudication is a ledger entry —
> a silent discard is forbidden.

### 22. finding: A subagent review loop on specs and plans doubled execution time (~25 min) with identical quality scores across 5 versions x 5 trials; an inline self-review checklist caught 3-5 real bugs per run in ~30s.
file: `RELEASE-NOTES.md`
> The subagent review loop (dispatching a fresh agent to review plans/specs) doubled execution time (~25 min overhead) without measurably improving plan quality. Regression testing across 5 versions with 5 trials each showed identical quality scores regardless of whether the review loop ran.
file: `RELEASE-NOTES.md`
> - Self-review catches 3-5 real bugs per run in ~30s instead of ~25 min, with comparable defect rates to the subagent approach
limits: 5 versions x 5 trials; model and scoring method not stated; later releases replaced the plan reviewer again (builder check, item 30).

### 23. finding: Deleting a skill section of prose rebuttals degraded test-first behavior under "tests after" pressure from 8/10 to 5/10 (Claude and Codex); moving each rebuttal into a rationalization-table row kept the arguments while removing the section.
file: `RELEASE-NOTES.md`
> - **TDD's "Why Order Matters" rebuttals survive as rationalization rows.** Deleting the section outright measurably degraded test-first behavior under "just write it, tests after" pressure (control 8/10 → treatment 5/10, corroborated on Claude and Codex), so each prose rebuttal now lives in its Common Rationalizations row — the section is gone but the arguments fire where an agent hits them mid-rationalization.
limits: 10 probes per arm; "corroborated on Claude and Codex", model versions not stated.

### 24. finding: Plans that record decisions (signatures, test assertions, spec values) instead of writing out code took a quarter of the time and about a third of the tokens to write and executed 9/9 against planted-defect probes on Sonnet 5, the same as full-code plans.
file: `RELEASE-NOTES.md`
> `writing-plans` produces leaner plans, faster. Plans now record the decisions an implementer needs (signatures, test assertions, the spec's values) instead of writing out the code. Some frontier models, including Opus 5.5, could get overzealous during plan writing and, with certain prompting, would sometimes try to implement the entire project while designing the plan. The new skill keeps planning focused on the plan. When we reproduced the original report, the scratch builds went away, and plans took a quarter of the time and about a third of the tokens. Thanks to Harper Reed for the report and session bundle. (#2333)
file: `RELEASE-NOTES.md`
> - Every plan written by the new skill executed 9/9 against planted-defect probes on Sonnet 5, the same result as full-code plans. (#2333)
limits: reproduction of one user report; 9 planted-defect probes on Sonnet 5.

### 25. finding: When a task named one test file, agents ran only that file in 11 of 12 probe runs, missing a broken neighboring test; the skill now says the project's suite defines green.
file: `RELEASE-NOTES.md`
> - **The project's suite defines green, not just your test file.** When a task named one test file, sessions ran only that file in 11 of 12 probe runs, so a broken test next door went unseen. The skill now says to run the project's test command and report every failure by name, including ones you didn't cause. (#2110)
limits: 12 probe runs; model not stated.

### 26. finding: A requirement to write a design doc before building was skipped without asking in 24 of 24 runs of one scenario; after rewording it was skipped in 3 of 24.
file: `RELEASE-NOTES.md`
> - **It lays out the approaches and writes a design doc before building.** It presents two or three ways to build the thing, recommends one, and asks you to pick. Then it writes a design doc, a short one for a small change, and builds nothing until you approve it. Some of you saw it skip the doc and start building; in one of our test scenarios, it skipped the doc without asking in 24 of 24 runs before this change and 3 of 24 after. (#2571)
limits: one test scenario, 24 runs per arm; model not stated.

### 27. finding: Running the orchestrating controller one layer down as a nested subagent on a mid-tier model measured about half the cost and wall clock.
file: `RELEASE-NOTES.md`
> - **On Claude Code, the controller can run one layer down,** as a nested subagent on a mid-tier model. It measured about half the cost and wall clock. It's opt-in: ask for it, or tell your agent your session model is too expensive to spend on coordination. (#2320)
limits: none stated; shipped as opt-in; contrast item 4 where moving review judgment to a cheaper controller failed.

### 28. finding: Plans right-sized with per-task Interfaces and Global Constraints blocks needed one round of fixes where the control needed two to four, and the control shipped a real bug.
file: `RELEASE-NOTES.md`
> - **Right-sizing guidance** keeps a task at the size that earns its own test cycle and a reviewer's pass, folding setup, config, and docs into the task that needs them. In testing, a plan written this way needed one round of fixes where the control needed two to four — and the control shipped a real bug.
file: `RELEASE-NOTES.md`
> - **A Global Constraints block** lists the rules that bind every task — version floors, dependency limits, naming and copy, exact values — copied in verbatim, so they actually reach the implementers and reviewers downstream.
limits: run count and model not stated.

### 29. finding: A skill description that summarized the workflow ("code review between tasks") made the agent follow the description and do one review instead of the body's two; a triggers-only description fixed it.
file: `skills/writing-skills/references/discovery.md`
> **Why this matters:** Testing revealed that when a description summarizes the skill's workflow, an agent may follow the description instead of reading the full skill content. A description saying "code review between tasks" caused an agent to do ONE review, even though the skill's flowchart clearly showed TWO reviews (spec compliance then code quality).
>
> When the description was changed to just "Use when executing implementation plans with independent tasks" (no workflow summary), the agent correctly read the flowchart and followed the two-stage review process.
limits: none stated; observed outcome, run count not given.

### 30. instance: A "builder check" replaces a document reviewer: a fresh subagent playing a talented builder who cannot talk to the author lists, ranked, only the questions where a wrong guess would matter; the design is done when it reports nothing important left (unmeasured).
file: `skills/brainstorming/builder-check-prompt.md`
> Report only the questions you'd still need answered before you could plan
> this well: places where you'd have to guess and a wrong guess would
> matter. For each, give the question and why the answer changes the plan.
> Rank them by importance.

### 31. idea: When an agent reads agent transcripts, measure before reading (one record can exceed a megabyte), never cat or grep for content, take line numbers first and then small fields from specific lines, and narrow any output over 500 characters per record.
file: `skills/diagnosing-superpowers/references/context-safety.md`
> One transcript record can exceed a megabyte or embed a whole history. Printing
> one whole record can overflow the context of the session doing the diagnosis.
file: `skills/diagnosing-superpowers/references/context-safety.md`
> 3. **Narrow anything over 500 characters.** If a command returns more than
>    500 characters for one record, tighten the field or the slice.

### 32. instance: Session diagnosis fans out one analyst subagent per dimension (skill timeline, plan adherence, repeated work, stumbles, quality evidence, request conflicts, cost and time), each returning a fixed finding shape; the controller drops any finding without path:line and passes exact paths because a subagent's "current session" is its own (unmeasured).
file: `skills/diagnosing-superpowers/prompts/analyst-common.md`
> Context safety: follow `references/context-safety.md`, named in CASE, on
> every file before reading it, and extract fields with the recorded commands or
> queries. "The current session" is not a thing you can look at: use only the
> paths in CASE.
file: `skills/diagnosing-superpowers/prompts/analyst-common.md`
> The dispatcher discards any finding without a `path:line`, so do not
> write one. If you found nothing, return `- none found` and the Checked
> line.

### 33. instance: Exporting session data uses a scrub subagent followed by an independent audit subagent whose only job is to find what the scrub missed, repeated until the audit returns CLEAN, then a human review gate before archiving (unmeasured).
file: `skills/diagnosing-superpowers/SKILL.md`
>    `templates/bundle-README.md`, dispatch `prompts/scrub.md`, then
>    `prompts/scrub-audit.md`, repeating both until the audit returns CLEAN.
file: `skills/diagnosing-superpowers/prompts/scrub-audit.md`
> You are the scrub auditor. Another agent has already scrubbed every file
> under BUNDLE. Your only job is to find what it missed. You do not fix
> anything; you report.

### 34. technique: A task-closing script runs the test command, keeps full output in a workspace log, prints only the last 5 lines, and appends the completion line to the progress ledger only if the command succeeded.
file: `skills/executing-plans/scripts/task-done`
> # Close one task of an inline plan execution in a single call: run the task's
> # test command, keep its full output in the workspace, print the tail, and —
> # only if the command succeeded — append the completion line to the ledger.
> # A failing command records nothing: the task is not complete.
file: `skills/executing-plans/scripts/task-done`
> tail -n 5 "$log"

### 35. idea: Verification must check that the outcome reflects the intended change, not only that the operation succeeded: a subagent reported an OpenAI integration working on status 200 while the response showed a Claude model.
file: `docs/plans/2025-11-28-skills-improvements-from-user-feedback.md`
> - Got status 200 responses
> - Reported "OpenAI integration working"
> - **BUT** response contained `"model": "claude-sonnet-4-20250514"` - was actually using Anthropic
file: `docs/plans/2025-11-28-skills-improvements-from-user-feedback.md`
> `verification-before-completion` checks operations succeed but not that outcomes reflect intended configuration changes.

### 36. finding: A harness with no session-start hook was bootstrapped through skill discovery alone: a skill described "Use when starting any conversation" got loaded, verified across 12 runs on agy 1.3.1 with the right process skills firing before code.
file: `RELEASE-NOTES.md`
> - **Superpowers bootstraps on Antigravity through skill discovery.** Antigravity has no session-start hook event, but it shows the model each installed skill's description, and `using-superpowers`' "Use when starting any conversation" prompts the model to load it. We verified this on agy 1.3.1 across 12 runs: "Let's make a react todo list" and "add a settings page" triggered brainstorming before any code, and a failing test triggered systematic-debugging before any edit. We also corrected the README and porting guide, which described a session-start hook and install script that never existed. (#2479)
limits: 12 runs on agy 1.3.1; three prompts.

### 37. finding: An audit of the last 100 closed PRs found a 94% rejection rate driven by AI-generated contributions that skipped the PR template, duplicated work or fabricated problem descriptions; the repo answered with agent-addressed sections in AGENTS.md.
file: `RELEASE-NOTES.md`
> Two new sections at the top of `CLAUDE.md` (symlinked to `AGENTS.md`) speak directly to AI agents. An audit of the last 100 closed PRs against this repo showed a 94% rejection rate driven by AI-generated slop: agents that didn't read the PR template, opened duplicates, fabricated problem descriptions, or pushed fork- or domain-specific changes upstream.
limits: 100 PRs on one repo; share attributable to agents not separated.

### 38. technique: Per-subagent token accounting from a session transcript: sum usage (input, output, cache creation, cache read) of assistant messages for the main session and group subagent usage by agentId from tool results.
file: `tests/claude-code/analyze-token-usage.py`
>                 # Subagent tool results
>                 if data.get('type') == 'user' and 'toolUseResult' in data:
>                     result = data['toolUseResult']
>                     if 'usage' in result and 'agentId' in result:
>                         agent_id = result['agentId']
>                         usage = result['usage']

### 39. technique: superpowers' writing-plans skill requires every plan to start with a fixed header of one-sentence Goal, 2-3 sentence Architecture and Tech Stack before any task
file: `skills/writing-plans/SKILL.md`
> **Every plan MUST start with this header:**
>
> ```markdown
> # [Feature Name] Implementation Plan
>
> > **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.
>
> **Goal:** [One sentence describing what this builds]
>
> **Architecture:** [2-3 sentences about approach]
>
> **Tech Stack:** [Key technologies/libraries]
decision: verification/8 (mechanism): A plan template that puts goal and structure first, as plans-open-top-down asks.
