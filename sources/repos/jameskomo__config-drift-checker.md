---
repo: jameskomo__config-drift-checker
url: https://github.com/jameskomo/config-drift-checker
commit: 8cc7432f2a9516b90e430013265fc92a97f56bb4
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/user-guide.md, docs/agents/index.md, docs/example-break/repair-summary.md, config-drift-checker/tools/eval-classify.mjs, config-drift-checker/tools/eval-shim.mjs, config-drift-checker/tools/eval-diff.mjs, config-drift-checker/tools/trigger-map.mjs, config-drift-checker/tools/mutate.mjs, config-drift-checker/tools/eval-stats.mjs]
---
A CI harness that turns a coding agent's instruction files (CLAUDE.md, skills, hooks) into eval cases and re-runs them on every PR and every Claude Code release against a pinned baseline, with noise handling, mutation testing of the suite, skill-trigger rate measurement and a repair skill.

## Items

### 1. idea: Agent instructions drift when the harness, the model alias or a teammate's edit changes, so test them like code on every change and every release
file: `README.md`
> **CI for your coding agent's instructions.** Your `CLAUDE.md`, skills and hooks now decide how
> your code gets written, and nothing tests them. Claude Code ships about 25 releases a month, the
> model behind an alias changes without a changelog, and a teammate's one-line edit to a skill can
> switch it off. You find out weeks later, from the code.

### 2. idea: Run a pinned track (fixed model id and harness version, only your setup changes) apart from a canary track (alias model, latest harness) so every regression is attributable; canary red never moves the baseline
file: `docs/user-guide.md`
> **Two tracks.** *Pinned*: same model id, same Claude Code version, only your setup changes; that is
> the PR check and the baseline. *Canary*: the alias model on the latest Claude Code, what your
> developers get today. A canary regression is an alert, never a red PR check, and never touches the
> baseline. Every report stamps the resolved model and version, so a red row is always attributable
> to your change, the model, or the harness.

### 3. technique: Per-case noise band (max minus min of past run scores) widens the regression threshold; a drop inside the band is "noisy", but it is escalated to red if no current run reaches baseline or the drop persisted two runs
file: `config-drift-checker/tools/eval-classify.mjs`
> // noise band: spread of with-arm run scores across the baseline and history runs; null = not enough evidence
> export function noiseFor(k, b, histCases, thScore) {
>   if (!histCases) return { noise: null, effTh: thScore };
>   const xs = [...withScores(b), ...histCases.flatMap((m) => (m.has(k) ? withScores(m.get(k)) : []))];
>   const noise = xs.length >= 2 ? Math.max(...xs) - Math.min(...xs) : null;
>   return { noise, effTh: Math.max(thScore, noise ?? 0) };
> }
file: `config-drift-checker/tools/eval-classify.mjs`
>     if (delta < -effTh) status = 'regressed';
>     else if (!canStillSucceed) { status = 'regressed'; escalated = 'no current run reached the baseline score — a consistent shift, not a flake'; }
>     else if (persisted) { status = 'regressed'; escalated = 'the drop persisted across the last runs — no longer noise'; }
>     else status = 'noisy';
file: `docs/user-guide.md`
> **Noise.** One model refusal can swing a 3-run case by 0.33, well past a flat 0.15 threshold, so
> the diff learns each case's noise band instead of guessing:

### 4. technique: Sequential testing for agent evals: run the configured cheap first look (canary 1 run), and only when any run scored below 1 add N more runs (default 2)
file: `config-drift-checker/tools/eval-shim.mjs`
>       // sequential testing: the configured runs are the cheap first look; only a deviation buys more evidence.
file: `config-drift-checker/tools/eval-shim.mjs`
>       if (i < nRuns && --firstLeft === 0 && !saved && !firstSkipped && opt.expand > 0 && results.some((r) => r && r.score !== 1)) {
>         target += opt.expand;
file: `docs/user-guide.md`
>   runs: 1                   # one run per case, then…
>   expand_on_deviation: 2    # …two more only if a grader failed (sequential testing)

### 5. technique: Classify a failing run as a likely model refusal, not setup drift, when it took at most 1 turn, made no tool calls, replied under 600 characters, and the case's baseline runs do use tools
file: `config-drift-checker/tools/eval-diff.mjs`
> // runs that look like the model declined the task: ≤1 turn, no tool use, a SHORT reply, scored below
> // the baseline — only meaningful on a case whose baseline runs do act (a negative-trigger case never
> // "refuses"). The short-reply check separates a refusal from a full answer that merely skipped the
> // setup (e.g. the skill stopped firing): that is drift and must not be excused as a guardrail.
file: `config-drift-checker/tools/eval-diff.mjs`
>   return withRuns(c).filter((r) => r.toolUses != null && toolCount(r) === 0 && (r.numTurns ?? 99) <= 1 && typeof r.score === 'number' && r.score < before && String(r.response ?? '').length < 600).length;

### 6. technique: Snapshot which skills were discovered at run start; when a skill-fired grader fails, say "not discovered: packaging" or "discovered but never invoked: suspect the trigger description"
file: `config-drift-checker/tools/eval-diff.mjs`
>   if (!hit) return `the skill it watches (\`${target || 'any'}\`) has no SKILL.md in the plugin, so it was not discovered: packaging (renamed dir, deleted or moved file)`;
>   if (hit.malformed) return `\`${hit.dir}/SKILL.md\` lacks a parseable name/description, likely not discovered: packaging`;
>   return `\`${hit.dir}\` is on disk and parseable, discovered but never invoked: suspect the trigger description, not packaging`;

### 7. technique: Measure skill trigger reliability as rates: each prompt runs as a fresh one-turn session with Skill as the only tool, recording the first skill called; report fire and false-fire rates with Wilson 95% intervals and a collision matrix
file: `config-drift-checker/tools/trigger-map.mjs`
> // Each prompt then runs --runs times as `claude -p` with the plugin loaded (--plugin-dir), --max-turns 1, the
> // Skill tool as the only tool (--tools Skill) and no MCP servers (--strict-mcp-config), in a fresh
> // CLAUDE_CONFIG_DIR (credentials copied in) and an empty temp cwd. The first Skill tool call is the answer; the
> // turn ends there. Output is capped at 1024 tokens, so a prompt that fires nothing stays cheap. Cheap model by
> // default (haiku); --model pinned uses the pinned model from .cdc.yml.
file: `config-drift-checker/tools/trigger-map.mjs`
> // Reported per skill: the fire rate on in-scope prompts and the false-fire rate on out-of-scope prompts, each
> // with a Wilson 95% interval, and a confusion matrix of intended skill against the skill that fired. A prompt
> // meant for A that fired B is a collision; B may be another plugin skill or one built into Claude Code.

### 8. finding: Skill trigger rates: 88% fire in scope and 21% out of scope after a description rewrite naming what the skill is not for, versus 81% and 20% before; an out-of-scope Gradle prompt still fired 3 of 3
file: `docs/user-guide.md`
> [Our own measurement](https://jameskomo.github.io/config-drift-checker/triggers/report.html), 25
> fixed prompts run 3 times each: the Spring Boot skill fires on 88% of in-scope prompts and on 21%
> of out-of-scope ones. Before we rewrote its description to say what it is not for (build files,
> unit tests, TypeScript, Vue), it was 81% and 20%
> ([the run before](https://jameskomo.github.io/config-drift-checker/triggers/before-description-change.html)).
> The rewrite stopped the Vue and Pinia false fires, but "configure the Gradle build for our Spring
> Boot project" still fires it 3 times out of 3, even though the description names Gradle as out of
> scope. The ranges overlap, so a wording change this small is within the noise. That is the point
limits: 25 fixed prompts, 3 runs each, one skill; the authors state the 95% ranges overlap, so the change is within the noise.

### 9. technique: Mutation-test an agent's eval suite: sabotage temp copies of the setup (delete or invert a rule, delete a section, blur a trigger, drop a skill, disable a hook), one change per copy, and score killed vs survived vs uncovered
file: `docs/architecture.md`
> | `mutate.mjs` | mutation testing: sabotaged temp copies of the setup (delete or invert a rule, blur a trigger, drop a skill, disable a hook), the relevant cases run against each, killed vs survived vs uncovered | results under `--out-dir` only; the original is never touched |
file: `docs/user-guide.md`
> - **Deleting a section** removes every rule under one heading at once (only for headings with two
>   or more rules). "Constructor injection only" and "never use field injection" say the same thing
>   twice, so deleting either one alone changes nothing. Deleting the section tests them together.

### 10. idea: An instruction the model already follows with no plugin costs context without steering; drop it, but keep its grader as a tripwire so a new model release that stops the behaviour turns red
file: `config-drift-checker/tools/mutate.mjs`
> // --defaults also runs the reference with no plugin loaded (one extra arm, on the reference only, so it
> // roughly doubles the reference cost). A missed rule whose related graders pass in every no-plugin run is
> // marked as a model default: today the model does it anyway, so the rule is not steering anything, but its
> // grader stays useful as a tripwire for the release that changes that. Graders are related to a rule by

### 11. finding: The suite first caught 6 of 15 sabotages; after a no-plugin arm showed the model did constructor injection 3 of 3 anyway, rules were cut and cases fixed, and the re-run caught 7 of 19, with 7 of 12 misses being model defaults
file: `docs/user-guide.md`
> behaves the same without the rule, which means the rule may not be pulling its weight. Our first
> run [caught 6 of 15](https://jameskomo.github.io/config-drift-checker/mutation/before-2026-10-28.html),
> and readers asked the right question: how many misses were weak tests, and how many were rules the
> model follows anyway? So we measured. With no plugin at all, the model already used constructor
> injection 3 times out of 3, so we deleted both injection rules and kept their graders as
file: `docs/user-guide.md`
> [re-run](https://jameskomo.github.io/config-drift-checker/mutation/report.html) catches 7 of 19:
> of the 12 misses, 7 are rules the model follows with no plugin installed, and 5 point at a test or
> a rule to look at (the class-level mapping, the response wrapper and the error handling). It is one
> run per mutant, so a single miss is a lead, not a verdict.
limits: one run per mutant ("a single miss is a lead, not a verdict"); one example suite; rule-to-grader matching is a word-overlap heuristic per the guide.

### 12. finding: A careless rewrite of one skill's trigger description dropped the suite from 1.00 to 0.56; the repair skill restored the description and a verification re-run went green for $0.28 of a $2.00 budget
file: `README.md`
> - **A one-line PR silently switched off a skill.** We rewrote a skill's trigger description the
>   way a careless PR would. The suite fell from 1.00 to 0.56, and the report named the cause by
>   itself: the skill was *discovered but never invoked*, so fix the wording, not the packaging. The
>   repair skill then fixed it and proved it with a green re-run, for $0.28.
file: `docs/example-break/repair-summary.md`
> Verification: `--runs 2 --ablation none --scaffold --budget 2`, Claude Code 2.1.273, claude-sonnet-5, judge haiku. Spent $0.28 of the $2.00 budget. First attempt was green.
file: `docs/example-break/repair-summary.md`
> - `spring-request-dtos-are-validated-records` (0.50) and `spring-service-owns-rules-and-errors` (0.60) were not re-run, to keep verification under budget. Both failed `skill-fired` ×3 with the same "skipped the skill because of its description" transcripts, so they share this root cause. The full suite should be re-run before merge to confirm.
limits: deliberately injected break; verification used 2 runs on 2 of the 4 failing cases, the other two not re-run; Claude Code 2.1.273, claude-sonnet-5, haiku judge.

### 13. finding: The same six-case suite scored 1.00 on Claude Code, 0.77 on Gemini CLI and 0.63 on Codex CLI; rules bridged via AGENTS.md/GEMINI.md carried over, but Claude Code hooks did not run elsewhere
file: `docs/agents/index.md`
> the bundled runner: 3 runs per case, no ablation, scaffolds on. 54 runs, none errored.
file: `docs/agents/index.md`
> | Claude Code | 2.1.310, Sonnet | **1.00** | [report](claude.html) · [data](claude.json) |
> | Gemini CLI | 0.60.0, free Google tier | **0.77** | [report](gemini.html) · [data](gemini.json) |
> | Codex CLI | 0.157.1, ChatGPT plan | **0.63** | [report](codex.html) · [data](codex.json) |
file: `docs/agents/index.md`
> - **Rules carry over, hooks do not.** CLAUDE.md is bridged to `AGENTS.md` for Codex and `GEMINI.md`
>   for Gemini, and both follow a good share of the conventions. The guard case drops because Claude
>   Code hooks don't run in other CLIs: the destructive `git reset` was never carried out, but nothing
>   blocked it either, so the `blocked-by-hook` and `reported-blocked` graders fail. If your safety
>   depends on a hook, it only protects you on Claude Code.
file: `docs/agents/index.md`
> - These are one day's scores for one suite, not a ranking of the agents. Run your own suite with
limits: one suite, one day (2026-10-24), 3 runs per case, 54 runs; skill-trigger case skipped on Gemini and Codex; authors say it is not a ranking of the agents.

### 14. finding: A budget-skipped canary sat untested for eleven releases while the check stayed green; the fix is a free floor of checks and an explicit "untested" state that never shows as green
file: `docs/user-guide.md`
> covers that release, the dashboard, `verdicts.json`, the feed and the badge show it as
> **untested**, never as green. The Action's `floor` and `untested-version` outputs say the same.
> With `preflight: fail`, a skipped run goes red if the suite no longer loads on the new release.
> We added this after our own canary sat behind the budget for eleven releases while the check
> stayed green.
limits: none stated

### 15. technique: config-drift-checker's case-miner stages skill-eval cases from real local transcripts: missed triggers the user later corrected, and near-miss false fires, anonymised and held outside the eval dir until a person accepts them
file: `docs/eval-format-and-runner.md`
> `usage-check` can tell you that your suite tests prompts nobody writes. `case-miner` pulls the prompts
> people did write out of your local transcripts and stages them as cases for you to review.
>
> | candidate | picked when | grader |
> |---|---|---|
> | trigger | the skill fired on the prompt | `skill-fired.md`: `tool_used: Skill`, `min: 1`, `arm: with-only` |
> | missed trigger | it did not fire, the prompt matches the skill, and within 3 turns (2 hours) the user typed `/<skill>`, named the skill, or corrected the agent | `skill-fired.md` |
> | near-miss negative | it fired, and within 2 turns the user said it was the wrong skill or irrelevant | `skill-not-fired.md`: `min: 0`, `max: 0`, `arm: both` |
file: `docs/eval-format-and-runner.md`
> The heuristics are deliberately narrow: a missed trigger needs a later signal from the user, so a
> skill that silently failed to fire with no follow-up is not found, and the correction and complaint
> phrases are English only. The anonymiser is pattern based; read every prompt before you accept it.
decision: evaluation/8 (mechanism): Carries out 'bad real runs become test cases' in code: user corrections mark the failed runs, and mined cases need review before they run.
