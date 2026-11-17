---
repo: QoderAI__better-harness
url: https://github.com/QoderAI/better-harness
commit: b605532fcf1014bcb48d3e6940a5bc64e80cddd5
studied: 2026-11-16
files_read: [README.md, skills/better-harness/SKILL.md, skills/better-harness/references/finding-bound-fix.md, models/agent-work-loop.md, models/agent-work-loop-rationale.md, models/harness-engineering.md, scripts/harness-analysis/score-finding-consistency.mjs, scripts/review-trigger/cli.mjs, hooks/hooks.json.template, hooks/git-scripts/blast-radius.mjs, hooks/git-scripts/mapping-gate.mjs]
---
A multi-host coding-agent plugin (skill plus CLI) that audits the "harness" around a coding agent (instructions, tools, validation, delivery gates, learning capture) from project and session evidence, and produces evidence-bounded findings with scoped repair prompts. No measured results are reported.

## Items

### 1. technique: Review fans out to exactly three fresh read-only evidence agents (session, project, agent-assets), each given only its own evidence lane and none another's conclusions; specialists propose candidates, only the lead assigns severity and scores
file: `skills/better-harness/SKILL.md`
> Launch exactly three fresh, read-only agents in parallel. In Codex use
> `spawn_agent` with `fork_turns: "none"`; otherwise run the same briefs locally
> and independently. No evidence agent may delegate.
file: `skills/better-harness/SKILL.md`
> Give Agent 2 only the target, scoped history/current-change boundary,
> `bundle.lanes.projectHarness.data`, decision, risks, and owner limit. Require it to read
> [Project Harness Evidence](references/project-harness.md). It must not receive
> Session or Agent Customize conclusions.
file: `skills/better-harness/SKILL.md`
> three to five candidates, up to three in quick mode, and fewer when evidence is
> sparse. Specialists never assign final severity or scores.

### 2. idea: A configured capability, asset count or file presence is not evidence of use; agent-harness audits should only credit mechanisms tied to observed task episodes, and keep unobservable behaviour explicitly "Unobserved" rather than guessing
file: `models/agent-work-loop.md`
> A configured capability is not observed use.
file: `models/agent-work-loop.md`
> Counts, filenames, asset presence, severity, age, churn, or score alone are not
> findings.
file: `skills/better-harness/SKILL.md`
> route inspection. Zero or high counts never create findings or scores. A

### 3. instance: Dimension scores are capped by the strongest evidence state reached: Missing/Unobserved 59, Present 74, Wired 84, Exercised 94, Outcome-supported 100 (unmeasured)
file: `models/agent-work-loop.md`
> | Highest supported evidence | Absolute score ceiling |
> | --- | --- |
> | `Missing`, `Unobserved`, or `Not applicable` | 59 |
> | `Present` | 74 |
> | `Wired` | 84 |
> | `Exercised` | 94 |
> | `Outcome-supported` | 100 |

### 4. technique: Report validator rejects any dimension score below 70 that has no linked finding pointing back to that dimension, forcing low scores to be justified by a concrete finding
file: `scripts/harness-analysis/score-finding-consistency.mjs`
> export const AGENT_WORK_LOOP_LOW_SCORE_FINDING_THRESHOLD = 70;
file: `scripts/harness-analysis/score-finding-consistency.mjs`
>       errors.push(`summary dimension ${dimensionId} score ${dimension.score} is below ${threshold} and requires at least one linked finding whose dimensionRefs links back to ${dimensionId}`);

### 5. technique: Agent Stop hook computes change blast radius and test mapping; a non-trivial change with no changed test files becomes a warning/error finding, and the hook skips itself when stop_hook_active is set to avoid re-trigger loops
file: `hooks/hooks.json.template`
>             "command": "node scripts/review-trigger/cli.mjs --mode=stop --json"
file: `scripts/review-trigger/cli.mjs`
>   if (changeLevel !== "low" && changedTestFiles.length === 0 && metrics.changedFiles > 0) {
>     findings.push(withFingerprint(withReviewRecommendation({
>       id: "change-test-evidence.large-change-without-tests",
file: `scripts/review-trigger/cli.mjs`
>   if (options.input?.stop_hook_active) {

### 6. technique: After a finding-bound fix, one fresh read-only subagent with no parent conclusions judges the repair verified/partial/blocked from the locked pre-fix findings, actual outputs and validation results, and may not rescan, edit or rescore
file: `skills/better-harness/references/finding-bound-fix.md`
> Launch exactly one fresh read-only subagent. Do not pass parent conclusions and
> do not let it delegate. Require it to read the unchanged pre-fix
> `findings.json` and [Agent Work Loop](../../../models/agent-work-loop.md), then
> give it only the bound finding, actual outputs, changed paths, target-owned
> validation results, and refreshed integrity envelope. It must not rescan the
> project, author findings, change severity, rewrite Assignment Summary, edit
> files, or change Agent Work Loop scores.

### 7. idea: Validating a fix in the same window proves repair state, not effectiveness; effectiveness claims need a later comparable task showing the repaired mechanism was used and improved the result without regressions
file: `models/agent-work-loop.md`
> Call the dimension scores **Loop Effectiveness** in reader surfaces. They change
> only when a comparable later Task Episode or independent outcome window shows
> that the repaired mechanism was routed, applied, and improved the result without
> guardrail regression. Same-window validation proves repair state, not later
> effectiveness.

### 8. idea: A strong agent harness is measured by executable, mechanically enforced feedback (repeatable, verifiable, recoverable, auditable), not by the amount of docs or CI files; AGENTS.md/CLAUDE.md are only entrypoints
file: `models/harness-engineering.md`
> Strong Harness Engineering is not "many docs" or "many CI files". It makes agent
> work repeatable, verifiable, recoverable, and auditable.
file: `models/harness-engineering.md`
> Do not treat the presence of `AGENTS.md`, `CLAUDE.md`, Copilot instructions, or
> a README as strong harness evidence by itself. They are context entrypoints; keep
> checking whether they connect to executable feedback.
