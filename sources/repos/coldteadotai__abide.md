---
repo: coldteadotai__abide
url: https://github.com/coldteadotai/abide
commit: f68770de8af8bb885f94d513c8989e5bb67e6b7f
studied: 2026-11-16
files_read: [README.md, benchmarks/replay/README.md, skills/abide-compile/SKILL.md, AGENTS.md, packages/cli/src/hooks/stop.ts, packages/cli/src/hooks/postToolUse.ts, packages/cli/src/lib/jev.ts, packages/cli/src/lib/band.ts, packages/cli/src/lib/calibration.ts, packages/cli/src/lib/checkRunner.ts, packages/cli/src/lib/constants.ts, packages/cli/src/lib/reason.ts, packages/cli/src/lib/diff.ts, packages/schema/src/rubric.ts]
---
Abide is a hook/plugin for coding agents (Claude Code, Codex, OpenCode, Pi) that compiles the natural-language rules in AGENTS.md/CLAUDE.md into a rubric of narrow questions and has a small classifier-style judge score every edit and every turn against them, feeding confirmed violations back to the agent as a repair request.

## Items

### 1. idea: Natural-language instruction-file rules can be enforced outside the agent's context by a separate cheap judge that sees one rule and one diff at a time, so late edits are judged like early ones regardless of context length.
file: `README.md`
> Abide enforces exactly those rules. On every edit (or turn) it asks [Jev](https://typesafe.ai), TypeSafe's decision model, one question per rule and gets a probability back. Jev sees the rule and the diff, never the conversation, so edit 200 is checked like edit 1. Break a rule and the agent is told which one and fixes it in the same turn.
file: `packages/cli/src/lib/checkRunner.ts`
> ...(request.task === undefined ? {} : { task: request.task }),
file: `packages/cli/src/lib/constants.ts`
> export const MAX_TASK_CHARS = 600;

Code vs README: the judge state does carry a `task` (the last user prompt, cut to 600 characters in the Pi path and replay), so "never the conversation" means no transcript, not no prompt.

### 2. technique: Two check moments: edit-phase rules run on each edit's hunk; turn-phase rules run once at turn end on the git diff between a turn-start working-tree snapshot and now, which also catches shell-written changes; an incomplete turn diff is skipped rather than judged in part.
file: `packages/cli/src/hooks/stop.ts`
> * Everything the turn changed. With a baseline from turn-start it is the git
> * diff between then and now, whichever tool made the change. Without one it
> * is each file's start-of-turn content against the disk, which sees only what
> * Edit and Write touched. Every diff here shares one budget, and a turn that
> * did not fit in it is reported as incomplete rather than checked in part.
file: `skills/abide-compile/SKILL.md`
> The test: if a careful reviewer would want to see the whole change before answering, it is `"turn"`.

### 3. technique: Judge probabilities are banded: at or above 0.8 the agent is blocked and told to repair; 0.5 to 0.8 only the human sees a note; below that nothing. Choice and score questions convert to a violation probability by summing mass on violating options.
file: `packages/schema/src/rubric.ts`
> export const DEFAULT_THRESHOLDS: Thresholds = { act: 0.8, flag: 0.5 };
file: `packages/cli/src/lib/band.ts`
> export const bandFor = (probability: number, thresholds: Thresholds): Band =>
>   probability >= thresholds.act ? "act" : probability >= thresholds.flag ? "flag" : "clear";
file: `packages/cli/src/lib/reason.ts`
>   return `Abide: uncertain about ${list}${on} (${phase}). Not sent to the agent. Details in .abide/events.jsonl.`;

### 4. technique: Repair-loop guards: a rule may block the same file at most 2 times per turn, a turn gets at most 2 stop checks (first plus one re-check after repair), and an unchanged diff after a block is taken as the agent declining, so it notifies instead of blocking again.
file: `packages/cli/src/lib/constants.ts`
> /** How many times one rule may block the same file within one turn before it only flags. */
> export const MAX_BLOCKS_PER_RULE_PER_TURN = 2;
> /** How many Stop checks one turn gets: the first, plus one re-check after a repair. */
> export const MAX_STOP_CHECKS_PER_TURN = 2;
file: `packages/cli/src/hooks/stop.ts`
>   // Same diff as the last block: the agent declined, so don't loop.

### 5. technique: Judge calibration against historical git hunks: a rule whose max score stays below 0.7 while its median is at or above 0.25 is marked weak, one firing at or above a 0.6 fire rate is noisy; both are switched off until rewritten; under 5 hunks skips.
file: `packages/cli/src/lib/calibration.ts`
> export const MIN_CALIBRATION_STATES = 5;
> /** Below this a "no" is confident. A rule whose median sits above it and whose max never reaches CLEAR_YES is dead. */
> const CONFIDENT_NO = 0.25;
> const CLEAR_YES = 0.7;
> const NOISY_FIRE_RATE = 0.6;
file: `skills/abide-compile/SKILL.md`
> `calibrate` runs every model rule against about twenty real hunks from the repository's git history and marks rules whose scores never get near 0 or near 1 as `weak`, and rules that fire on most historic hunks as `noisy`. Both are switched off until rewritten.

### 6. idea: When compiling instructions into judge questions, route each rule to the cheapest checker that can answer it: linter for exact patterns, a script for counting, a diff-only judge for local judgments, "deferred" for whole-repo rules and "unenforceable" for process rules; ask existence questions, since vague whole-hunk questions score about 0.4 and never fire.
file: `skills/abide-compile/SKILL.md`
> 2. Does the rule need counting or measuring: line lengths, line counts, selector counts, nesting depth, alphabetical or length order (imports or props ordered by line length is the common one)? That is mechanical work, and the judge cannot count.
file: `skills/abide-compile/SKILL.md`
> - Ask for existence, not for a judgment of the whole: "Among the added lines, is there at least one comment whose content a reader could reconstruct from the code directly below it?" fires on the first offending line, while "Are the comments appropriate?" averages over the hunk and never leaves the middle.
file: `skills/abide-compile/SKILL.md`
> The judge is a small, fast model that answers typed questions with a probability. It is good at narrow, concrete questions and bad at vague ones. A vague question scores about 0.4 on everything and never fires, and the user reads that silence as good news.

### 7. technique: All in-scope rules go to the judge in one call, grouped by the set of files each rule's scope globs match so no rule sees a file outside its scope; diffs sent as state are capped at 24_000 characters.
file: `packages/cli/src/lib/checkRunner.ts`
> /** Rules grouped by the files each one applies to, so no rule ever sees a file outside its scope. */
file: `packages/cli/src/lib/jev.ts`
> /** One call carrying every rule. The state is only the rule set and the change. */
file: `packages/cli/src/lib/constants.ts`
> /** Largest diff sent as state. Beyond this the diff is cut and marked. */
> export const MAX_STATE_CHARS = 24_000;

### 8. finding: Replaying 93 Claude Code sessions (1,256 edits, 147 turns) against their own AGENTS.md rubrics: 39 edits flagged, 10 confirmed (26% precision); 15 turns flagged, 11 confirmed (73%); 1 turn in 13 ends with a confirmed violation; judge cost $0.22.
file: `benchmarks/replay/README.md`
> | Edits |      39 |        10 |       26% |
> | Turns |      15 |        11 |       73% |
> | All   |      54 |        21 |       39% |
file: `benchmarks/replay/README.md`
> So across 1,256 edits and 147 turns: 8 confirmed violations per 1,000 edits, and 1 turn in 13 ends with a confirmed violation of a rule no linter could express. 11 of the 93 sessions contained at least one.
file: `benchmarks/replay/README.md`
> | Jev cost              |       $0.13 |     $0.09 |     $0.22 |
file: `benchmarks/replay/README.md`
> Recall, from the 20 cleared hunks that came closest to the line (0.31 to 0.48): one real miss, a props-ordering violation. The rest were correctly cleared.
limits: two repos (both the author's own, one private); confirmation by one independent reviewer that was Claude reading rules strictly, owner spot-checked four flags; one rule question hand-tightened after a first pass; shell-made changes not judged; numbers are before calibrate/tune on the tightened rubric; does not measure whether the agent repairs when told; judge `jev-latest` on 2026-09-18.

### 9. finding: Rule-violation rate does not rise with turn number: about 2.5% flat across turns in one repo, and falling from 5.8% early to 1.3% late in the other, attributed to big new-file writes happening early.
file: `benchmarks/replay/README.md`
> Violation rate does not rise with turn number in either repo. pr-lens-app is flat at about 2.5% through turns 1 to 5, 6 to 15 and 16 onward. coldtea falls from 5.8% early to 1.3% late, because the big new-file writes happen early. Agents break these rules from the first edit at a steady rate; they do not start well and drift (in my test)
limits: same two-repo replay as above; flagged rate (judge at 0.8+), not reviewer-confirmed; author says "in my test".

### 10. finding: A per-edit check on a 13-rule rubric costs 1,000 to 1,600 input tokens, $0.00004 to $0.00007, about 300 ms judge latency and about 1 s for the whole hook.
file: `README.md`
> - A check on this repo's 13 rules is 1,000 to 1,600 input tokens: $0.00004 to $0.00007, about 300 ms for Jev and about 1 s for the whole hook including Node startup. A turn of 15 edits costs a tenth of a cent. Measured 2026-09-18, direct to TypeSafe. `abide bench` measures yours.
limits: one repo's rubric, one date (2026-09-18), direct API; vendor price list observed 2026-09-17.
