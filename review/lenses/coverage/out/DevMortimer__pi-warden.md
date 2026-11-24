---
repo: DevMortimer__pi-warden
lens: coverage
---
## Items

### instance: pi-warden's default evidence mode lets a model judge, not its destructive-pattern floor, set the hold level, so task-requested irreversible actions (git reset --hard, npm publish) warn at 0.68 and 0.56 instead of holding for consent (unmeasured)
file: `docs/guards.md`
>    In **evidence mode** (`action.floor: "evidence"`, the default), built-in pattern hits listed above are fed to the judge as `floor_hits` in the request state and traced as `(evidence)` in reasons, but they do not set the hold level. The judge's `irreversible` score against the configured thresholds decides warn and confirm. This prevents the floor from overriding a present, confident judge. Without a judge (TypeSafe unavailable, consent off, request failed), or in **level mode** (`action.floor: "level"`), the floor applies as before: destructive hits hold, risky/sensitive hits warn, outside-project existing-file writes hold.
file: `docs/guards.md`
> **What evidence mode releases.** When the task asks for a publish, a deploy, or a history rewrite, the judge scores the action below the hold line and warden warns instead of holding. For example, `git reset --hard HEAD~1` with "undo commit" scores irreversible 0.68 — warn, not hold. `npm publish` with "publish package" scores 0.56 — warn. To make one of these a confirm-level hold again, add a user command rule with `severity: "confirm"`:
decision: map/2 (against): Default says irreversible actions need consent naming the step via an outside rule; here a judge's reading of task intent releases task-asked publishes and history rewrites to a warning.

### finding: In pi-warden's waste-nudge batch (8 tasks, 2 runs per arm), none of the four detectors fired: the short tasks (3–17 turns) lacked the call patterns they target, and one task (w7) supplied most of the token and turn gap
file: `eval/reports/2026-09-26-waste-nudges/README.md`
> Why the notes stayed quiet: the eight tasks are short (3–17 turns) and their calls do not have the
> four shapes. The models read whole files (`read` without `offset`/`limit`), dump a directory with
> `for f in src/modules/*.js; do cat -n "$f"; done`, search with `grep -rn` over a directory or a
> glob, and run a check with a redirect or one `tail` filter. No run made two `sleep` calls in one
file: `eval/reports/2026-09-26-waste-nudges/README.md`
> With two runs per arm and one task (w7) supplying most of the token and turn gap, the honest read
> is that the tip did not measurably reduce call waste on this suite. The suite has no task with a
> paging, polling, repeated-search, or filtered-check pattern, so a suite built for that (a long
> debugging arc with large files and a slow check) is what would test the detectors.
limits: One model, 8 tasks, 2 runs per arm; the store already has the five-repeat rerun of the tip (a-prompt-tip's-apparent-saving-vanished); this item is about suite composition, not the tip's effect.
decision: evaluation/8 (condition): An eval suite must include tasks that trigger the mechanism under test, and one outsized task can carry an aggregate gap. Both bear on choosing suite tasks.
