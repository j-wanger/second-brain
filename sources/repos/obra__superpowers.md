---
repo: obra__superpowers
url: https://github.com/obra/superpowers
commit: 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
studied: 2026-11-16
files_read: [README.md, hooks/session-start, skills/subagent-driven-development/SKILL.md, skills/subagent-driven-development/scripts/task-brief, skills/writing-skills/SKILL.md, skills/writing-skills/references/persuasion-principles.md, docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md, docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md, docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md, docs/superpowers/specs/2026-07-30-codex-efficiency-fixes-design.md]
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
