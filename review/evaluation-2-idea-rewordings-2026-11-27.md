# evaluation/2: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md (owner answer "Yes"). Unsigned ideas and techniques are direct statement edits with History at the evaluation theme closeout (none of these has a direct record). Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-2-metadata-2026-11-27.json only (not repeated here).

## keep-eval-tasks-comparable-in-size (principle; no direct record)
- Conflict: its statement makes comparable size a rule for every evaluation; evaluation/2 asks for comparable tasks for the question, or differences explained and the conclusion limited, coverage of the range the product handles, and no silent discarding of relevant large cases.
- Current (37 words): "Keep the tasks in an evaluation comparable in size. On a task much larger than the rest, a score mostly measures its size, such as how many options the tests cover, rather than the skill being evaluated."
- Draft (38 words): "Compare tasks of comparable size for the question asked, or describe the size differences and limit the conclusion. On a task much larger than the rest a score can mostly measure its size; keep relevant large cases visible."
- Display name: "Keep size differences from distorting comparisons" (slug kept; current "Keep evaluation tasks comparable in size").
- Path: direct statement edit with History at the evaluation theme closeout.

## success-decays-with-horizon (principle; no direct record)
- Conflict: its statement says success falls fast, often near per-step reliability raised to the step count; evaluation/2 assumes no universal exponential decline, keeps required dependencies, actual turns and time distinct, and tests the longer workflows the product needs.
- Current (35 words): "On a task that chains dependent steps, success falls fast as steps are added, often close to per-step reliability raised to the step count. A benchmark sampled at short horizons overstates success on long workflows."
- Draft (35 words): "On tasks that chain dependent steps, success fell as steps were added in several small studies, sometimes close to a geometric decline. Test the longer workflows the product needs rather than extrapolating from short tasks."
- Display name: "Success can fall with the number of dependent steps" (slug kept; current "Success falls with the number of dependent steps").
- Path: direct statement edit with History at the evaluation theme closeout.

## check-difficulty-labels-against-outcomes (principle; no direct record)
- Conflict: its statement requires checking each label tier before reporting by it; evaluation/2 treats labels as useful starting information, asks what a label means and whose experience it reflects, and checks it against relevant agent outcomes before relying on it as agent difficulty.
- Current (33 words): "Task difficulty labels that authors assign only roughly track how hard tasks are for agents. Check each label tier against measured outcomes, such as success, turns and cost, before reporting results by it."
- Draft (36 words): "Author difficulty labels can help select tasks but only roughly track how hard tasks are for agents. State what a label means and check it against relevant agent outcomes before relying on it as agent difficulty."
- Display name: "Author difficulty labels are a starting point to check against agent outcomes" (slug kept; current "Author difficulty labels are a rough guide; check them against measured outcomes").
- Path: direct statement edit with History at the evaluation theme closeout.

## human-time-is-a-chosen-difficulty-scale (principle; no direct record)
- Conflict: its statement frames human time only as a partial difficulty scale; evaluation/2 keeps human effort as an important product measure in its own right, asks whose time and whether measured or estimated, and checks it against agent outcomes before using it as agent difficulty.
- Current (39 words): "Task difficulty measured as human completion time depends on which humans set it, by several-fold, and misses how messy a task is. Label the reference humans as a choice; agent scores on one scale do not carry to another."
- Draft (37 words): "Human completion time depends on which humans set it, by several-fold, and misses how messy a task is. State whose time it is; it can stay a product measure of human effort, not proof of agent difficulty."
- Display name: "Human completion time is a chosen scale, still useful for human effort" (slug kept; current "Human completion time is a chosen, partial scale of task difficulty").
- Path: direct statement edit with History at the evaluation theme closeout.

## understanding-not-editing-limits-agents (principle; no direct record)
- Conflict: its statement says understanding, not editing, is the hard part for tool-using coding agents; the preread found that too categorical: static size and gold-patch features predicted repair or failure in other studies, and evaluation/2 treats lines changed and tool calls as informative, not universal measures.
- Current (38 words): "For tool-using coding agents, understanding code, not editing it, is the hard part: lines edited can be a poor gauge of difficulty, and size alone is often scripted around. The measured link to failure is weak so far."
- Draft (34 words): "For tool-using coding agents, understanding code can be harder than editing it: lines edited can misgauge difficulty and size alone is sometimes scripted around. Static size and patch features predicted failure in other studies."
- Display name: "Understanding code, not editing it, can limit coding agents" (slug kept; current "Coding agents are limited by understanding code, not editing it").
- Path: direct statement edit with History at the evaluation theme closeout.

## task-hardness-by-spent-budget (principle; no direct record)
- Conflict: its statement makes spent budget the gauge of difficulty and says a quick exit settles nothing; evaluation/2 requires no minimum spend, lets a quick failure expose a real weakness, says a long attempt can be wasted effort, and keeps refusals, clarifications, broken environments and exhausted budgets visible as outcomes.
- Current (34 words): "Judge a benchmark task's difficulty by the budget a serious attempt spent, not by failure alone. A quick exit, such as a refusal, a clarification request or a setup error, settles nothing about difficulty."
- Draft (37 words): "A failed attempt alone does not prove a task hard: record the budget and conditions it ran under. Keep refusals, clarifications, setup errors and capped runs visible as outcomes; a quick failure can still expose a weakness."
- Display name: "Read a failed attempt with the budget and conditions it ran under" (slug kept; current "A failed attempt shows a task is hard only if it spent real budget").
- Path: direct statement edit with History at the evaluation theme closeout.

## time-horizon-logistic-fit (technique; no direct record)
- Conflict: its name presents the 50% human-length horizon as capability; evaluation/2 does not treat a task completed half the time as sufficiently reliable and requires no mandatory horizon curve or statistical model.
- Current (40 words): "Rate tasks by skilled-human completion time, fit per agent a logistic of binary success on log2 human minutes, and invert it at a success rate such as 50%. The fit is unreliable at high success rates and with few points."
- Draft (40 words): "Rate tasks by skilled-human time, fit per agent a logistic of success on log2 human minutes, and invert it at a chosen success rate. A 50% horizon is not dependable reliability; fits weaken at high success and with few points."
- Display name: "Read an agent's time horizon at a chosen success rate" (slug kept; current "Measure capability as the human task length an agent finishes half the time").
- Path: direct statement edit with History at the evaluation theme closeout.

## sample-eval-tasks-from-commit-history (technique; no direct record)
- Conflict: its statement gives one source's exclusion of bulk and trivial commits as the way to sample; evaluation/2 lets a focused study use a justified subset with its scope clear and relevant large or easy cases not silently discarded.
- Current (38 words): "Sample eval tasks from git history: code excludes bulk (over 60 files) and trivial (under 15 lines) commits, a no-tool model labels the rest from subject and body only, and a seeded per-commit hash order fixes the sample."
- Draft (37 words): "One source samples eval tasks from git history: bulk (over 60 files) and trivial (under 15 lines) commits are excluded, a no-tool model labels the rest, and a seeded hash order fixes the sample. State any exclusions."
- Display name: unchanged ("Sample eval tasks from commit history with a seeded order").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| keep-eval-tasks-comparable-in-size | principle | no direct record | 37 | 38 | Keep size differences from distorting comparisons |
| success-decays-with-horizon | principle | no direct record | 35 | 35 | Success can fall with the number of dependent steps |
| check-difficulty-labels-against-outcomes | principle | no direct record | 33 | 36 | Author difficulty labels are a starting point to check against agent outcomes |
| human-time-is-a-chosen-difficulty-scale | principle | no direct record | 39 | 37 | Human completion time is a chosen scale, still useful for human effort |
| understanding-not-editing-limits-agents | principle | no direct record | 38 | 34 | Understanding code, not editing it, can limit coding agents |
| task-hardness-by-spent-budget | principle | no direct record | 34 | 37 | Read a failed attempt with the budget and conditions it ran under |
| time-horizon-logistic-fit | technique | no direct record | 40 | 40 | Read an agent's time horizon at a chosen success rate |
| sample-eval-tasks-from-commit-history | technique | no direct record | 38 | 37 | unchanged |

## Scope and reconciliation
- Scope: evaluation/2's bundle holds 32 items (6 ideas, 6 techniques, 20 evidence), all in the reviewer's preread; this inventory read all 32 statements, the ideas' frontmatter and relations, and every incoming relation to the six ideas.
- Overlap with the evaluation/1 queue: none. No slug or field here appears in review/evaluation-1-idea-rewordings-2026-11-26.md or review/evaluation-1-metadata-2026-11-26.json; both files are unchanged.
- Not drafted: log-run-length-per-cell, oracle-state-per-turn, split-fractional-scores-for-logistic and one-axis-size-benchmark are optional measurement designs whose statements do not conflict. Evidence statements report what studies found and are not rewritten; their scope limits are carried in the decision's Why.
- Incoming relations from other decisions' items carry no reason text (author-difficulty-moderate from harness-engineering/6 and own-errors-in-context-raised-later-errors from verification/7 attach as evidence+); none conflicts.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- none

## JSON (drafts)
```json
[
 {
  "slug": "keep-eval-tasks-comparable-in-size",
  "draft": "Compare tasks of comparable size for the question asked, or describe the size differences and limit the conclusion. On a task much larger than the rest a score can mostly measure its size; keep relevant large cases visible.",
  "display_name": "Keep size differences from distorting comparisons"
 },
 {
  "slug": "success-decays-with-horizon",
  "draft": "On tasks that chain dependent steps, success fell as steps were added in several small studies, sometimes close to a geometric decline. Test the longer workflows the product needs rather than extrapolating from short tasks.",
  "display_name": "Success can fall with the number of dependent steps"
 },
 {
  "slug": "check-difficulty-labels-against-outcomes",
  "draft": "Author difficulty labels can help select tasks but only roughly track how hard tasks are for agents. State what a label means and check it against relevant agent outcomes before relying on it as agent difficulty.",
  "display_name": "Author difficulty labels are a starting point to check against agent outcomes"
 },
 {
  "slug": "human-time-is-a-chosen-difficulty-scale",
  "draft": "Human completion time depends on which humans set it, by several-fold, and misses how messy a task is. State whose time it is; it can stay a product measure of human effort, not proof of agent difficulty.",
  "display_name": "Human completion time is a chosen scale, still useful for human effort"
 },
 {
  "slug": "understanding-not-editing-limits-agents",
  "draft": "For tool-using coding agents, understanding code can be harder than editing it: lines edited can misgauge difficulty and size alone is sometimes scripted around. Static size and patch features predicted failure in other studies.",
  "display_name": "Understanding code, not editing it, can limit coding agents"
 },
 {
  "slug": "task-hardness-by-spent-budget",
  "draft": "A failed attempt alone does not prove a task hard: record the budget and conditions it ran under. Keep refusals, clarifications, setup errors and capped runs visible as outcomes; a quick failure can still expose a weakness.",
  "display_name": "Read a failed attempt with the budget and conditions it ran under"
 },
 {
  "slug": "time-horizon-logistic-fit",
  "draft": "Rate tasks by skilled-human time, fit per agent a logistic of success on log2 human minutes, and invert it at a chosen success rate. A 50% horizon is not dependable reliability; fits weaken at high success and with few points.",
  "display_name": "Read an agent's time horizon at a chosen success rate"
 },
 {
  "slug": "sample-eval-tasks-from-commit-history",
  "draft": "One source samples eval tasks from git history: bulk (over 60 files) and trivial (under 15 lines) commits are excluded, a no-tool model labels the rest, and a seeded hash order fixes the sample. State any exclusions.",
  "display_name": null
 }
]
```
