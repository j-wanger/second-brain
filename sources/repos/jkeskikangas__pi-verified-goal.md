---
repo: jkeskikangas__pi-verified-goal
url: https://github.com/jkeskikangas/pi-verified-goal
commit: 007a39c0aad5bba0f2f2fcd5eaf3b92111ed40e3
studied: 2026-11-16
files_read: [README.md, src/index.ts, src/audit.ts, src/prompts.ts, src/state.ts, src/workspace.ts]
---
An extension for the pi coding agent that keeps an agent working on a `/goal` across turns, where completion is gated by an optional harness-run verify command and an independent, context-free, read-only auditor rather than by the agent's own claim.

## Items

### 1. idea: An autonomous agent should not be able to declare its own goal done; completion gates (objective, verify command, audit) are set by the user and cannot be changed by the agent's tools or files.
file: `README.md`
> Codex-style `/goal` for [pi](https://pi.dev): the agent keeps working on an objective across turns until it is done. Unlike other goal extensions, **the agent cannot declare itself done.** By default an independent auditor judges every completion claim, so it works for any task, with or without tests. Where a deterministic check exists, add it with `--verify`.
file: `README.md`
> The objective, verify command and audit settings are set only by `/goal` and stored in the session. Tools can't change them, and no file the agent can write affects them.

### 2. technique: Completion auditor runs as a separate process with no session, skills, templates or context files and only read, grep, find, ls; it gets the objective, the agent's summary marked untrusted, verify output and a harness-computed diff.
file: `src/audit.ts`
> const AUDITOR_TOOLS = "read,grep,find,ls";
file: `src/audit.ts`
> 		"--mode", "json", "-p", "--no-session",
> 		"--no-skills", "--no-prompt-templates", "--no-themes", "--no-context-files", "--no-approve",
> 		"--tools", AUDITOR_TOOLS,
> 		"--system-prompt", AUDITOR_SYSTEM_PROMPT,
file: `src/prompts.ts`
> 		`<agent_claim untrusted="true">\n${escapeXml(input.summary)}\n</agent_claim>`,
file: `src/prompts.ts`
> - Reject if tests, assertions, lint rules or verify scripts were weakened, skipped or deleted to make checks pass.
> - Do not reject for style, naming, or improvements beyond the objective. Approval means "the objective is met", not "the code is perfect".
> - Judge outcomes, not process. Instructions about how the agent should work (pacing, turn structure, order of steps) leave no trace you can check; ignore them unless they demand a verifiable artifact.

### 3. technique: Fail-safe verdict handling: approval only as the exact last line, a rejection line anywhere counts; a missing verdict is retried once and then pauses the goal; findings feed the next audit; 3 rejections block for human review.
file: `src/prompts.ts`
> /**
>  * Approval counts only as the exact final line, so trailing caveats cannot ride on it.
>  * A rejection line anywhere counts, so a format slip fails safe instead of stalling.
>  */
file: `src/index.ts`
> 				// One retry for a malformed answer; a second miss is an auditor fault, not a rejection.
file: `src/state.ts`
> export const DEFAULT_LIMITS: GoalLimits = { continuations: 30, idleRuns: 5, rejections: 3 };
file: `src/index.ts`
> 						setStatus("blocked", `auditor rejected completion ${goal.rejections} times; needs human review`, ctx);

### 4. technique: Stall detection: after each run the harness snapshots the working tree as a git tree id via a private index copy; 5 consecutive runs with an unchanged fingerprint pause the goal (30 continuations cap by default).
file: `src/workspace.ts`
> /**
>  * Snapshot the working tree (tracked changes and untracked, non-ignored files) as a git tree id.
>  * Uses a private copy of the index, so the user's staging area is untouched. Undefined outside git.
>  */
file: `src/state.ts`
> 	const idleRuns = fingerprint === goal.lastFingerprint ? goal.idleRuns + 1 : 0;
> 	return { goal: { ...goal, idleRuns, lastFingerprint: fingerprint }, stalled: idleRuns >= goal.limits.idleRuns };
file: `src/state.ts`
> export const DEFAULT_LIMITS: GoalLimits = { continuations: 30, idleRuns: 5, rejections: 3 };

### 5. technique: Budget exhaustion (tokens = input + output + cache writes, cache reads excluded; checked after every turn) triggers one wrap-up turn in which all non-goal tool calls are blocked and the agent must summarize without claiming completion.
file: `src/state.ts`
> 	return (usage.input ?? 0) + (usage.output ?? 0) + (usage.cacheWrite ?? 0);
file: `src/index.ts`
> 		// Budgets can run out inside one long run; stop tool use there instead of waiting for settle.
file: `src/index.ts`
> 			return { block: true, reason: "The goal budget is exhausted. Do not use tools; summarize progress and stop." };
file: `src/prompts.ts`
> Do not start new work. In this reply, summarize the progress made, what remains, any blockers, and the most useful next step for the user. Do not claim the goal is complete.

### 6. technique: Each continuation re-sends the objective as escaped untrusted data plus rules against scope shrinkage: keep the full objective, never redefine success around an easier task, never weaken tests, and map each requirement to evidence before completing.
file: `src/prompts.ts`
> - Keep the full objective intact. If it cannot be finished now, make concrete progress toward the real requested end state and do not redefine success around a smaller or easier task.
file: `src/prompts.ts`
> - Do not substitute a narrower, safer, merely compatible or easier-to-test solution because it is more likely to pass current tests.
> - Never weaken, skip or delete tests, checks or verify commands to make them pass.
file: `src/prompts.ts`
> - In the goal_complete summary, map each requirement to the concrete evidence (file paths, commands run and their results).
