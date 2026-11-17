---
repo: QoderAI__better-harness
url: https://github.com/QoderAI/better-harness
commit: b605532fcf1014bcb48d3e6940a5bc64e80cddd5
studied: 2026-11-16
files_read: [README.md, skills/better-harness/SKILL.md, skills/better-harness/references/finding-bound-fix.md, models/agent-work-loop.md, models/agent-work-loop-rationale.md, models/harness-engineering.md, scripts/harness-analysis/score-finding-consistency.mjs, scripts/review-trigger/cli.mjs, hooks/hooks.json.template, hooks/git-scripts/blast-radius.mjs, hooks/git-scripts/mapping-gate.mjs, docs/blog/2026-07-30-better-harness-is-now-open-source.md, docs/blog/2026-08-09-agent-plugin-engineering.md, docs/blog/2026-08-14-harness-inspector.md, docs/blog/2026-09-09-organizational-harness-engineering.md, references/agent-customize/skill-eval.md, references/session-evidence/session-usage-efficiency.md, references/agent-customize/mcp-review.md, docs/specs/2026-08-31-mcp-context-efficient-access-review.md, references/agent-customize/memory-review.md, references/loop-engineering/learning-loop-research-basis.md, references/loop-engineering/learning-loop-patterns.md, references/loop-engineering/loop-discovery.md, references/agent-customize/agents-md-review.md, references/agent-customize/hooks-review.md, references/agent-customize/agent-hooks.md, .agents/skills/triangulate-spec-review/SKILL.md, .agents/skills/triangulate-spec-review/references/review-loop.md, test/cli/better-harness-cli.test.mjs, test/fixtures/help-side-effect-guard.mjs, test/skills-docs/doc-link-graph.test.mjs, references/project-harness/sensitive-write-boundary.md, references/project-harness/recovery-evidence.md, references/project-harness/agent-verify-loop.md, references/project-harness/verification-environment.md, docs/adrs/harness-checkpoint-experiment-compare.md, packages/harness/src/experiment/axis.ts, packages/harness/src/compare/verdict.ts, skills/intent-correlation-analysis/SKILL.md, skills/intent-correlation-analysis/references/claim-contract.md, skills/intent-correlation-analysis/scripts/validate-analysis.mjs, docs/specs/2026-08-13-inspector-contextual-commit-compaction.md, docs/specs/2026-09-09-session-performance-analysis.md, packages/better-harness-desktop/rust/evidence-host/src/performance/intervals.rs, packages/better-harness-desktop/rust/evidence-host/src/performance/analyze.rs, skills/better-harness/references/findings-review.md, skills/better-harness/references/session-repeated-workflows.md, AGENTS.md]
deepened: 2026-11-16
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

### 9. idea: A Skill existing, being discovered, loaded, executed and improving results are five different facts; the failure mode "routed-but-not-applied" (Skill found and SKILL.md read, required steps never performed) needs trace-level process coverage, not just outcome checks
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> A Skill existing, being discovered, being loaded, being executed, and finally
> producing an improvement are five different things.
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> One failure mode deserves special attention: fake usage, where the Agent finds
> the Skill and reads `SKILL.md` but never performs the steps it requires. Better
> Harness calls this **routed-but-not-applied**.
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> Outcome improvement and process coverage are both required; neither alone is
> enough.

### 10. instance: Skill evaluation protocol holds task, model, tools, permissions and environment constant and runs three arms (no Skill, current Skill, candidate Skill), also tracking time, tokens and side effects; static-only evidence is capped at quality 59 (unmeasured)
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> Holding the task, model, tools, permissions, and test environment constant, we
> run three arms: no Skill, current Skill version, candidate Skill version.
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> the key steps were executed, whether verification was complete, the time and
> token cost, and whether extra side effects appeared. Otherwise a Skill that looks
> "better" may simply be using more permissions or more resources.
file: `references/agent-customize/skill-eval.md`
> Apply the E0 ceiling of 59 to any combined quality statement until dynamic
> evidence exists.
file: `references/agent-customize/skill-eval.md`
> Token telemetry calibrates cost estimates. It does not prove that the Skill was
> selected correctly, applied to the task, or improved the accepted outcome.

### 11. technique: A test builds the Markdown link graph of the Skill directory and fails if any shipped reference doc is unreachable from SKILL.md, so progressive-disclosure routing cannot silently break after a refactor
file: `test/skills-docs/doc-link-graph.test.mjs`
>   // Every reference doc shipped with the skill must be reachable from
>   // SKILL.md, otherwise agents can never be routed to it.
file: `test/skills-docs/doc-link-graph.test.mjs`
>     assert.ok(reachable, `${rel} is not linked from any harness doc`);
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> The goal of context orchestration is not to make the Agent read more, but to
> make the right knowledge enter the context at the right moment through a path
> that still works.

### 12. technique: Contract tests run every CLI help path under a guard module that throws on reads outside the allowed root, writes, stdin, child processes and network, testing what an entry point may do rather than its text
file: `test/cli/better-harness-cli.test.mjs`
>     ["write", "import { writeFileSync } from 'node:fs'; writeFileSync('guard-probe.txt', 'x');", "HELP_GUARD_WRITE"],
>     ["stdin", "import { readFileSync } from 'node:fs'; readFileSync(0, 'utf8');", "HELP_GUARD_STDIN"],
>     ["process", "import { spawnSync } from 'node:child_process'; spawnSync('git', ['rev-parse', '--show-toplevel']);", "HELP_GUARD_PROCESS"],
>     ["network", "import { connect } from 'node:net'; connect({ host: '127.0.0.1', port: 1 });", "HELP_GUARD_NETWORK"],
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> > If a program can decide it, do not make the model guess. If it needs semantic
> > judgment, do not force it into a string assertion.

### 13. idea: Specs and tests for agent behaviour should constrain observable behaviour, not wording; fine-grained acceptance criteria lead AI-written tests to match Skill text word by word, which passes while the feature is broken
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> Spec-driven work has a boundary too. When acceptance criteria are written too
> finely, AI tends to turn tests into word-by-word matching against the Skill text
> instead of verifying real behavior, which makes the tests less stable. A spec
> should constrain observable behavior, not freeze specific wording.
file: `AGENTS.md`
> - Do not add pattern-matching assertions as a shortcut for coverage. A
>   `assert.match(source, /functionName/)` proves a string exists; it does not prove
>   the behaviour works, it passes while the feature is broken, and it fails when an
>   unrelated rename touches the text. If the only way to observe something is to
>   grep for it, the code needs an exported seam, not a regex.

### 14. idea: End-to-end plugin tests should launch the real agent host from a neutral directory so it cannot borrow the current repo's config or context; the model's answer counts only as behaviour evidence and pass/fail is decided deterministically
file: `docs/blog/2026-08-09-agent-plugin-engineering.md`
> Starting from a neutral directory prevents the Agent from accidentally borrowing
> configuration, context, or undeclared dependencies from the current repository,
> which would make "it works" look more optimistic than reality. At the same time,
> whatever `qodercli` answers counts only as model-behavior evidence; whether the
> run passes is still decided by deterministic evidence such as the local
> validator, artifact inspection, and Git status.

### 15. technique: Spec review runs at least two different agent CLIs (Claude, Qoder, Cursor, Codex) on the same read-only prompt returning P1/P2/P3 JSON; reviewers never edit, the lead merges, and acceptance requires no P1/P2 rather than an average score
file: `.agents/skills/triangulate-spec-review/SKILL.md`
> 3. Use the same read-only prompt for every reviewer. Ask for structured
>    `P1`/`P2`/`P3` findings and a `p1_p2_clear` boolean.
> 4. Run at least two reviewers; prefer three when available.
file: `.agents/skills/triangulate-spec-review/SKILL.md`
> - Pass raw artifacts and task-local context to reviewers, not intended answers.
file: `.agents/skills/triangulate-spec-review/SKILL.md`
> - Do not declare acceptance from an average score. Acceptance requires no
>   `P1`/`P2` findings from the required review surface.
file: `.agents/skills/triangulate-spec-review/references/review-loop.md`
> claude -p --permission-mode dontAsk --max-budget-usd 0.50 --tools Read,Glob,Grep,LS

### 16. idea: When distilling Skills from sessions, frequency is a poor signal (rereads from thin context, retries of failing commands); keep paths that recur across similar tasks and are supported by the final output and verification
file: `docs/blog/2026-08-14-harness-inspector.md`
> Clearly not the most frequent tool call. An agent may reread the same file over and over because its context was thin, or retry a failing command repeatedly — behavior that is frequent but is more likely noise than reusable engineering experience.
file: `docs/blog/2026-08-14-harness-inspector.md`
> What is worth keeping is usually a work path that recurs across similar tasks *and* is supported by the final output and verification result
file: `skills/better-harness/references/session-repeated-workflows.md`
> - `occurrences`, repeated turns, retries, or copied history count as one run;
> - several Episodes in one context group do not establish independent demand;

### 17. instance: MCP review treats a high server/tool count as inventory, not a finding; only after demonstrated pressure (eager schemas, selection errors, round trips, payloads, discovery turns) does it recommend Tool Search, MCP-to-CLI, Code Mode or Context Engineering, and claims gains only from like-for-like runs that include correctness and latency (unmeasured)
file: `references/agent-customize/mcp-review.md`
> A high configured Server or tool count is an inventory signal, not by itself a
> finding that MCP is "too many."
file: `references/agent-customize/mcp-review.md`
> Schema bytes, catalog size, and tool count are surface-pressure evidence, not
> exact prompt-token savings. External benchmark numbers are investigation leads,
> not universal thresholds. Claim a measured improvement only from a like-for-like
> comparison using the same task, model, permissions, data snapshot, and success
> criteria. Include correctness and latency with context/token cost; lower token
> use is not a win when task success or necessary evidence falls.
file: `docs/specs/2026-08-31-mcp-context-efficient-access-review.md`
> Risk is primarily premature remediation: a large catalog can be healthy when
> the host already loads tools lazily, while an apparently small catalog can
> still cause expensive polling or payloads.

### 18. idea: Changing the model-facing execution shape (MCP to CLI, Code Mode) changes context and orchestration, not privilege; keep auth, audit and confirmations, and keep large intermediate data out of context only with a reviewable receipt
file: `references/agent-customize/mcp-review.md`
> Changing the model-facing execution shape changes context and orchestration,
> not the underlying privilege. CLI and Code Mode in particular are not
> permission escapes:
file: `references/agent-customize/mcp-review.md`
> - keep large intermediate data outside active model context only when the model
>   does not need it for a decision, and retain a reviewable receipt with tool
>   identity, status, counts, timing, omissions, and artifact identity/digest;

### 19. instance: Memory is ranked below current instructions, verified repository state and project knowledge; it is a recall lead, a conflicting memory is marked stale-or-conflicting rather than merged, and learning is tracked as capture, relevance, adoption, outcome (unmeasured)
file: `references/agent-customize/memory-review.md`
> Memory is a recall lead, not the source of mandatory rules or current facts.
> When it conflicts with a current instruction, spec, or verified artifact, keep
> the current source, record `stale-or-conflicting`, and do not silently merge
> the two.
file: `references/agent-customize/memory-review.md`
> Correction captured? -> relevant here? -> consulted/applied next time?
> -> comparable outcome improved?
file: `references/agent-customize/memory-review.md`
> - **A final response closes the loop:** a final message terminates an agent
>   turn, not a validation or acceptance boundary.

### 20. instance: Learning-loop detection requires two independent comparable task episodes with the same reviewed signature, pairs each pattern with a negative control, and counts protective hook blocks as successful controls rather than friction (unmeasured)
file: `references/loop-engineering/learning-loop-patterns.md`
> Two independent, comparable Task Episodes with the same reviewed signature are
> the default recurrence threshold. Three episodes, or two with the same explicit
> user correction, raise confidence. A single severe safety event may create a
> Readiness candidate but must not be called repeated.
file: `references/loop-engineering/learning-loop-patterns.md`
> Protective Hook/Gate blocks are successful controls, not friction.
file: `references/loop-engineering/learning-loop-patterns.md`
> | `routed-but-not-applied` | Relevant asset was loaded and the required reviewed step was explicitly not followed | opportunity | exercise | Loaded asset with missing adherence instrumentation |

### 21. idea: Self-improvement that edits prompts, memory, tools or Skills is scaffold improvement and must not be reported as a capability gain; published methods that reliably improve all add an acceptance gate (held-out score, Pareto frontier, paired baseline), and loosely controlled self-revision is the failure mode
file: `references/loop-engineering/learning-loop-research-basis.md`
> Keep the boundary explicit in reader-facing output. Repository-side evolution
> changes reviewable scaffold artifacts; it does not change model capability, and
> a scaffold gain must never be reported as a capability gain.
file: `references/loop-engineering/learning-loop-research-basis.md`
> Every published result that reliably improves over its starting point adds an
> acceptance gate. Loosely controlled self-revision is reported as the failure
> mode, not the baseline.
file: `references/loop-engineering/learning-loop-research-basis.md`
> | Accept an edit only when a held-out score strictly improves | SkillOpt | Absent. `stopOrRevertCondition` records a revert trigger; there is no held-out acceptance gate. |

### 22. instance: AGENTS.md/CLAUDE.md review treats every line as context cost: at most 80 lines is healthy, 121-180 borderline, over 180 overloaded, 200+ a finding; commands and risk rules go early because long sessions lose low-signal middle content (unmeasured)
file: `references/agent-customize/agents-md-review.md`
> Treat every line as context cost. Include guidance only when it prevents an
> agent mistake that the repository cannot make obvious by inspection.
file: `references/agent-customize/agents-md-review.md`
> - Put commands and critical risk rules early; long sessions are more likely to
>   lose low-signal middle content.
file: `references/agent-customize/agents-md-review.md`
> - `<=80` lines: healthy root size when commands and risk rules are complete.
> - `81-120` lines: acceptable for multi-tool or multi-runtime repositories.
> - `121-180` lines: borderline; require a clear split rationale and links to
>   deeper docs instead of embedded workflows.
> - `>180` lines: overloaded root by default.
file: `references/agent-customize/agents-md-review.md`
> - `200+` lines in a root-only `AGENTS.md` or `CLAUDE.md` is a finding.

### 23. technique: Session latency analysis splits a tool call's lifecycle into dispatch wait, approval, hooks and actual shell execution, and unions overlapping intervals so concurrent tools and subagents are not double counted; a 349.182 s Bash lifecycle held only 108 ms of shell execution
file: `docs/specs/2026-09-09-session-performance-analysis.md`
> - AC-3: A Bash lifecycle of 349.182 seconds with a 108 ms shell interval shows
>   both values, with dispatch wait and hooks distinct. It is never labelled as
>   349 seconds of command execution.
file: `packages/better-harness-desktop/rust/evidence-host/src/performance/analyze.rs`
>         ("model", "long-model", 10_000),
>         ("dispatch", "dispatch-wait", 1000),
>         ("tool-execution", "tool-return-wait", 1000),
>         ("shell", "shell-execution", 1000),
>         ("permission", "approval-wait", 1000),
>         ("hook", "hook-duration", 1000),
file: `packages/better-harness-desktop/rust/evidence-host/src/performance/intervals.rs`
> pub fn length(spans: Vec<Interval>) -> i64 {
>     union(spans).iter().map(|(a, b)| b - a).sum()
> }

### 24. technique: Harness/model A-B experiments derive the treatment axis from lane configs: only two lanes differing on exactly one of harness, runtime profile or model may yield an attributable verdict; zero moved axes measures run-to-run noise, more is confounded, and a historical trajectory is a baseline only under full identity including prompt hash
file: `packages/harness/src/experiment/axis.ts`
>  * - exactly two lanes, differing on exactly one axis, is attributable
>  * - zero moved axes measures repeatability, not a treatment
>  * - two or more moved axes is confounded
>  * - an observed lane joins as a baseline only under full identity
file: `packages/harness/src/experiment/axis.ts`
>     // The usual case. A historical session answered its own prompt inside its own
>     // prior context, so it is a different task even when the intent looks alike.
>     missing.push("promptHash-mismatch");
file: `docs/adrs/harness-checkpoint-experiment-compare.md`
> per-contrast verdicts are decided by the existing matched-pair
>   decision policy, including the two-matched-pair floor. A contrast whose
>   lanes ran once each is attributable in principle but reports
>   `insufficient_evidence`, never a promotion
file: `packages/harness/src/compare/verdict.ts`
>   const minimumMatchedPairs = requireInteger(policy.minimumMatchedPairs, `${path}.minimumMatchedPairs`, 2);

### 25. instance: Agent verify loops use a four-valued verdict (pass, fail, unobserved, blocked); missing evidence is never pass, a run that judged zero cases fails, a flaky case counts as unobserved, and the aggregate follows the weakest matched case (unmeasured)
file: `references/project-harness/agent-verify-loop.md`
> Never map missing evidence to `pass`: "no error found" without the required
> evidence is `unobserved`, and only `pass` counts as acceptance.
file: `references/project-harness/agent-verify-loop.md`
> - **An empty run fails.** A run that executed zero of its matched cases is not
>   `pass`, whatever its exit code.
file: `references/project-harness/agent-verify-loop.md`
> A `flaky` case contributes to
> the aggregate verdict as `unobserved` until the source is pinned
file: `references/project-harness/agent-verify-loop.md`
> - The probe checks the environment outcome, never the system's or the agent's
>   own success claim.

### 26. instance: After a failing check the agent first attributes its source (local change, infrastructure, upstream drift) before editing; repair rounds are bounded, each must test a different hypothesis, rerun the same case with unchanged assertions, and go to a human at the bound (unmeasured)
file: `references/project-harness/agent-verify-loop.md`
> A verdict is where the loop turns, not where it ends. Without a stated
> continuation an agent improvises, and the cheapest improvisation is to make the
> judge more permissive.
file: `references/project-harness/agent-verify-loop.md`
> Each round records the round number, the root-cause hypothesis it tested, the
> change scope it applied, and the rerun verdict. Every round must advance a
> *different* hypothesis; re-testing the same hypothesis with a slightly
> different edit is not a round of progress and should not consume the budget as
> if it were.
file: `references/project-harness/agent-verify-loop.md`
> Agree the round bound before the loop runs. At the bound, the case becomes
> `blocked` and goes to a human with the round record attached — the bound exists
> precisely because an agent cannot tell "one more attempt" from "wrong model of
> the problem".

### 27. idea: An agent's verification oracle must not be invented from the changed implementation: prove sensitivity with a known-good pass and a known-bad fail, and never let the step that changed the code approve a new baseline
file: `references/project-harness/verification-environment.md`
> An environment is not verified because the test process exited zero. The
> oracle must come from evidence not invented from the changed implementation.
file: `references/project-harness/verification-environment.md`
> tests is not positive evidence. A newly generated baseline must not be approved
> by the same automated step that changed the implementation.
file: `references/project-harness/verification-environment.md`
> - **AI-written oracle as sole evidence:** implementation and expected result can
>   share the same mistake.

### 28. instance: Writes to project-control surfaces (root files, config, docs/specs, scripts, hooks, CI, migrations) need explicit, current, scoped confirmation before the diff exists; approval does not carry over and a task authorizes a protected write only by naming the surface (unmeasured)
file: `references/project-harness/sensitive-write-boundary.md`
> 3. Approval does not carry over. One confirmation covers one described write
>    set; a new task, session, or additional surface needs fresh confirmation.
> 4. A task instruction authorizes a protected write only when it names the
>    surface. "Fix the failing tests" does not authorize editing a CI workflow;
>    "update `.github/workflows/ci.yml` to fix the failing job" does.

### 29. technique: An intent-correlation analysis agent may only emit "proposed" claims; a validator rejects any claim whose evidenceStrength exceeds its strongest cited edge and any promotion of an edit target to a content change
file: `skills/intent-correlation-analysis/SKILL.md`
> - Never set `evidenceStrength` above the strongest cited edge; raw entity refs
>   are at most `observed`.
file: `skills/intent-correlation-analysis/scripts/validate-analysis.mjs`
>   if (rank[claim.evidenceStrength] > strongest) fail(`${label}.evidenceStrength is stronger than its cited evidence.`);
file: `skills/intent-correlation-analysis/references/claim-contract.md`
> The model owns only `proposed`. A human or a separate deterministic workflow may
> later record `confirmed`, `rejected`, or `superseded`, but those values are not
> valid in this analysis output.

### 30. instance: Token-usage analysis rules: a long session alone proves nothing about waste or model fit; recommending a model needs at least two medium/high-confidence reviewed samples per model in the same task family across two models, otherwise a controlled A/B; missing usage is never zero cost (unmeasured)
file: `references/session-evidence/session-usage-efficiency.md`
> Tool failures alone do not prove a poor outcome. A long session alone does not
> prove wasted tokens, poor decomposition, bad tooling, or a model mismatch.
> Agent self-report alone does not prove completion.
file: `references/session-evidence/session-usage-efficiency.md`
> - **Model-fit candidate**: require at least two Medium/High-confidence reviewed
>   samples per model in the same task family across at least two models.
file: `references/session-evidence/session-usage-efficiency.md`
> Never convert missing usage to zero cost.

### 31. instance: Agent hooks are the deterministic constraint layer; promote session evidence to hooks via log-only, warn, ask, block; latency budgets p95 at most 500 ms for Pre/Post tool hooks and 2 s for prompt, session and Stop hooks; never make security hooks async for speed (unmeasured)
file: `references/agent-customize/agent-hooks.md`
> session log -> normalized events -> recurring risk pattern -> earliest safe
> lifecycle point -> fixture replay -> log-only/warn/ask/block
file: `references/agent-customize/hooks-review.md`
> - high-frequency Pre/Post tool hooks: p95 at or below 500 ms;
> - prompt, session, and Stop hooks: p95 at or below 2 s;
file: `references/agent-customize/hooks-review.md`
> Never convert security, permission, approval, or blocking hooks to async only
> to improve latency.
file: `references/agent-customize/agent-hooks.md`
> Never send a suspected secret to another LLM for classification.

### 32. instance: The evaluation model was calibrated by having four model families each review 30 real GitHub projects (120 reports), then human calibration and reruns; the authors report this moved the model from static-asset checks to task-level evidence (unmeasured)
file: `docs/blog/2026-07-30-better-harness-is-now-open-source.md`
> The first internal evaluation selected 30 real
> GitHub projects. Four model families independently evaluated them using
> OpenAI's Harness Engineering article as a starting point, producing 120
> standardized reports.
file: `docs/blog/2026-07-30-better-harness-is-now-open-source.md`
> The first version still resembled a conventional software-engineering maturity
> scan. It focused on whether a project had documentation, tests, CI, and safety
> mechanisms. We soon learned that static assets cannot prove that an agent
> actually completed a task.
