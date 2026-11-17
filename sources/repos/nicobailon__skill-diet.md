---
repo: nicobailon__skill-diet
url: https://github.com/nicobailon/skill-diet
commit: b93e14766ef327e2ff1b1d44f93027fb654e880b
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CHANGELOG.md, skills/skill-diet/SKILL.md, skills/skill-model-gap/SKILL.md, skills/skill-diet/references/diet.md, skills/skill-diet/references/eval.md, skills/skill-diet/references/adapter.md, skills/skill-diet/references/formats.md, skills/skill-diet/references/tool-skills.md, skills/skill-diet/scripts/eval.mjs, skills/skill-diet/scripts/observe.mjs]
---
Two agent skills for shrinking other agent skills (SKILL.md files) and fixing skills that work worse on weaker models, backed by a before/after eval harness that runs real agent sessions and scores them.

## Items

### 1. idea: Place each fact at the lowest context level that still reaches the agent in time: description, SKILL.md, reference files, tool help, then tool replies and errors.
file: `skills/skill-diet/SKILL.md`
> Put each fact on the lowest level that still reaches the agent before it needs it.
file: `README.md`
> | the tool's own help | flags, allowed values, examples | when the agent picks that command |
> | the tool's replies, errors and checkers | the right name, the fix, the next step | when the agent calls the tool, or a guess is wrong |

### 2. finding: Dieting real skills cut 70–80% of tokens with no drop in test results, and surfaced documented commands that no longer worked.
file: `README.md`
> On real skills, a diet has cut 70–80% of the tokens with no drop in test results, and found commands the skill documented that no longer worked.
limits: none stated (number of skills, models and runs not given)

### 3. finding: For one CLI's command set, token cost relative to plain usage lines: markdown table 1.5×, TypeScript types 1.6×, JSON Schema 2.8×, OpenAPI 4.7×.
file: `README.md`
> Commands are written as plain usage lines, the way the agent types them, because that is the cheapest format. For the same set of commands on a real CLI:
>
> | Format | Tokens, relative to usage lines |
> | --- | --- |
> | usage lines | 1× |
> | markdown table | 1.5× |
> | TypeScript types | 1.6× |
> | JSON Schema | 2.8× |
> | OpenAPI | 4.7× |
limits: one real CLI's command set; tokenizer not stated

### 4. finding: Weaker models rarely opened a skill; one description change raised Kimi K2.7 Code from 78% to 98% and Claude Haiku 5.5 from 85% to 100% of runs passed, over 924 sessions on four models for $2.68.
file: `README.md`
> In the first trial, on a skill for messaging between agent sessions, Kimi and Haiku rarely opened the skill. One change to its description fixed that:
>
> | Model | Runs passed before | After |
> | --- | --- | --- |
> | Kimi K2.7 Code | 78% | 98% |
> | Claude Haiku 5.5 | 85% | 100% |
> | GPT-6 Luna, GLM-5.3 | 100% | 100% |
>
> The whole trial, 924 sessions on four models, cost $2.68.
limits: first trial, one skill (messaging between agent sessions), four models; GPT-6 Luna and GLM-5.3 already at 100%

### 5. technique: The eval scorer fails a slimmer skill when its pass rate drops by more than 2 standard errors, when a task passes every "before" run and no "after" run, or when under half the skilled runs read the skill.
file: `skills/skill-diet/scripts/eval.mjs`
> // A change within two standard errors is noise at these run counts; a bigger drop is a worse skill.
file: `skills/skill-diet/scripts/eval.mjs`
>     const se = Math.sqrt((b * (1 - b)) / rows[B].length + (a * (1 - a)) / rows[A].length);
file: `skills/skill-diet/scripts/eval.mjs`
>     if (b - a > 2 * se) flag(`WORSE ${A} passed ${Math.round(a * 100)}% of runs and ${B} ${Math.round(b * 100)}%, a bigger gap than chance explains. ${A}'s failing outputs show what it's missing.`);
file: `skills/skill-diet/scripts/eval.mjs`
>   if (read < skilled.length / 2) flag(`WARN only ${read} of ${skilled.length} runs that had the skill read it, so these scores mostly measure the tool's own text. To measure the skill, rerun in a new eval folder with prompts that name it. When comparing models, this is the loading gap skill-model-gap fixes through the description.`);

### 6. technique: Before each eval, three calibration runs check the agent adapter's isolation: quote a random canary line only its skill copy holds, answer NO-SKILL when given none, and run a shell command.
file: `skills/skill-diet/scripts/eval.mjs`
>   // A fresh line under the real skill's name and description: only the copy given to the adapter holds it, and an
>   // installed copy of the skill shows up in the run that gets none. A plain line: a model refused to quote "CANARY-…".
>   const canary = `Version ${Math.random().toString(36).slice(2, 10)}`;
file: `README.md`
> - **Calibration checks it.** Before every eval, three short runs must pass: the agent quotes a line only its copy of the skill holds, says it has no skill when given none (so an installed copy can't leak in), and runs a shell command. A broken adapter stops the eval instead of skewing it.

### 7. finding: A shipped session-log reader went stale: it missed calls inside Pi code-mode scripts and undercounted Claude Code errors by a third, while agents reading the current logs got both right.
file: `README.md`
> - **Your agent reads its own session logs.** Log formats change between agent releases, so any log reader we ship goes stale. Ours did: it missed calls made inside Pi's code-mode scripts and undercounted Claude Code errors by a third. Agents reading today's logs got both right.
limits: none stated

### 8. idea: Write eval tasks before changing the skill, hold back about a third untouched until the end, and keep a model-specific fix only if it helps the target without hurting other models.
file: `skills/skill-diet/references/diet.md`
> Write the eval tasks first ([eval.md](eval.md)), while **before** is the only version, so they can't be shaped around the new one.
file: `skills/skill-model-gap/SKILL.md`
> - **Tasks** per eval.md, each labeled with the case it covers. Split them blind and at random: about a third, at least one per case, go to a **held-back** folder whose `adapter` and `sk/` link to the tuning folder's. Held-back tasks get no runs until the end.
file: `skills/skill-model-gap/SKILL.md`
> `base` vs `tuned` on every model, held-back folder, 9 runs. Ship when the target gains more than 2 SE, no model is WORSE or MISSes, and `SKILL.md` stays within skill-diet's budget.

### 9. instance: Skill edits stop at the first step that handles the change: fix the tool, skip what the model does unaided, edit rather than append, and re-diet past 10% growth. (unmeasured)
file: `skills/skill-diet/SKILL.md`
> 1. **Fix it below the skill.** A mechanical mistake gets a clearer error, a check, or a test in the tool. Prose is for judgment calls.
> 2. **Check the model needs it.** If a fresh session does the right thing without the line, add nothing.
> 3. **Edit, don't append.** Change the line that already covers the idea. Each meaning lives in one place across `SKILL.md`, references, and the tool's docs.
file: `skills/skill-diet/SKILL.md`
> **Budget:** put `SKILL.md`'s size before and after in the commit message, and offset growth with a cut. When it is over 10% larger than at its last diet commit, or one idea appears in two places, do a full diet. `node scripts/eval.mjs check <skill-dir>` prints the size and checks links.

### 10. instance: A skill only the user starts is marked non-model-invocable so its description stops costing context in every session. (unmeasured)
file: `skills/skill-diet/references/diet.md`
> If only the user ever starts the skill, set `disable-model-invocation: true` (Codex: `policy.allow_implicit_invocation: false` in `agents/openai.yaml`) and give it a one-line description written for them. It then costs no context until it's started.
