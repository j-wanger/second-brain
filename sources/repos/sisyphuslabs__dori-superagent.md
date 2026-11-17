---
repo: sisyphuslabs__dori-superagent
url: https://github.com/sisyphuslabs/dori-superagent
commit: 06c4600b77f6e81ed9bd5b706d736bec07cf27b1
studied: 2026-11-16
files_read: [README.md, docs/hourly-loop.md, prompts/lead.md, prompts/duty.md, prompts/nudge.md, prompts/lane-footer.md, prompts/review.md, src/harness.ts, skills/dori-mode/SKILL.md, skills/dori-mode/references/done-protocol.md, skills/dori-mode/references/sessions.md, skills/dori-mode/scripts/src/lessons.ts, skills/dori-mode/scripts/src/launch.ts, skills/dori-mode/scripts/src/verify-pr.ts, skills/dori-mode/scripts/src/supervision.ts, skills/dori-mode/scripts/src/done-flow.ts, skills/dori-mode/scripts/src/freshness.ts]
---
A small multi-session coding-agent harness: one lead session talks to the human, each task runs as a separate agent session ("lane") in its own terminal tab, and a duty loop plus an hourly loop supervise lanes, gate merges and pull work from a backlog. A companion skill (Dori mode) adds a messenger front end, a registry of sessions and a checked done protocol.

## Items

### 1. technique: Merge gate needs a reviewer verdict receipt pinned to the exact PR head SHA plus at least one passing check; an empty check list is refused, and a push after review invalidates the receipt.
file: `src/harness.ts`
> async function gateRefusal(d: Deps, pr: PrRef, sha: string): Promise<[MergeOutcome, string] | undefined> {
>   const receipt = d.store.receipt(pr.id, sha);
>   if (!receipt) return ["no_receipt", `no review receipt at head ${sha.slice(0, 12)} (run: dori review ${pr.id})`];
>   if (receipt.verdict !== "CLEAR") return ["review_block", `review at ${sha.slice(0, 12)} is ${receipt.verdict}`];
file: `src/harness.ts`
> if (checks.length === 0) return ["no_checks", "no checks reported: an empty check list is never green"];
file: `README.md`
> A push after the review changes the head SHA, so the receipt no longer matches and the merge is refused (`review()` and `mergeGate()` in `src/harness.ts`).

### 2. technique: The reviewer is a fresh non-interactive agent session given only the PR at a pinned SHA; it must end with a VERDICT line, and with no parsable verdict no receipt is written.
file: `src/harness.ts`
> const argv = ["-p", "--no-session", ...(model ? ["--model", model] : []), text];
>   const res = await d.exec(d.agentCmd, argv);
>   if (res.code !== 0) throw new Error(`reviewer exited ${res.code}: ${res.stderr.trim()}`);
>   const verdicts = [...res.stdout.matchAll(/^VERDICT:\s*(CLEAR|BLOCK)\b/gm)];
>   const last = verdicts.at(-1);
>   if (!last) throw new Error("reviewer printed no VERDICT line; no receipt written");
file: `prompts/review.md`
> VERDICT: CLEAR   (no HIGH or MEDIUM findings)
> VERDICT: BLOCK   (at least one HIGH or MEDIUM finding)

### 3. technique: Messages to a busy agent are never typed into its pane; they queue in an inbox and are delivered as one batched prompt when the pane goes idle.
file: `src/harness.ts`
> const READY_TO_READ: readonly AgentStatus[] = ["idle", "done", "shell"];
file: `src/harness.ts`
> if (!READY_TO_READ.includes(status)) return false;
>   const body =
>     queued.length === 1
>       ? queued[0]!.text
>       : `${queued.length} messages arrived while you were busy:\n\n` +

### 4. technique: Silent worker sessions get a templated nudge at 10 and 20 idle minutes and are escalated to the lead at 40; waiting/blocked lanes are left alone and a working pane resets the clock.
file: `src/harness.ts`
> export const NUDGE_MINUTES = [10, 20, 40] as const;
file: `src/harness.ts`
> if (lane.status === "waiting" || st === "blocked") continue;
file: `prompts/nudge.md`
> [duty -> {{key}}] You have been idle for {{minutes}} minutes with no READY on record.

### 5. technique: A worker's "done" is a claim, not a fact: completion signals must be machine-checkable (merged PR, closed issue, command, file hash, URL) and a watcher re-runs them and refuses to close on unpushed work, with a 5-minute objection window.
file: `skills/dori-mode/references/sessions.md`
> **Why the `Done =` line has to be checkable:** the watcher closes lanes on its own, so it can only trust what it can read back itself. `launch` and `adopt` refuse any signal outside this list. Signals are joined with `;`, and every one has to pass.
file: `skills/dori-mode/references/sessions.md`
> Write the check so that it can fail. `command ["bun","test"] stdout~" 0 fail"` is a real check, while `command ["true"]` checks nothing.
file: `skills/dori-mode/scripts/src/done-flow.ts`
> else if (dirty.out.trim() || Number(ahead.out.trim()) > 0) reasons.push(`unpushed work in ${wt}`);
file: `skills/dori-mode/references/done-protocol.md`
> 3. If the Dori does not object within 5 minutes, the watcher closes the lane. Before closing, it reads back every `Done =` signal live. It refuses to close if any of your worktrees still has uncommitted tracked changes, or commits that are on no remote.

### 6. technique: Per-repo lessons are an append-only JSONL with an outcome field (pending/helped/no-effect/harmful/encoded); only pending or helped lessons, at most 8, are prepended to the next brief for that repo.
file: `skills/dori-mode/scripts/src/lessons.ts`
> export type LessonOutcome = "pending" | "helped" | "no-effect" | "harmful" | "encoded";
file: `skills/dori-mode/scripts/src/lessons.ts`
> return { lessons: lessons.filter((lesson) => lesson.outcome === "pending" || lesson.outcome === "helped").slice(0, 8), problems };
file: `skills/dori-mode/scripts/src/launch.ts`
> preamble: `${renderLessons(lessons)}${BRIEF_START}

### 7. technique: Each worker session has wall-clock, token and USD ceilings checked on every sweep; a hung call is detected when the agent's Running timer keeps growing with no report, checkpoint or file activity for 20 minutes.
file: `skills/dori-mode/scripts/src/supervision.ts`
> exceeds("wallMinutes", (now - Date.parse(lane.openedAt)) / 60_000);
>     exceeds("tokens", usage.tokens);
>     exceeds("costUsd", usage.costUsd);
file: `skills/dori-mode/scripts/src/supervision.ts`
> timer.seconds >= (this.options.hungAfterMinutes ?? 20) * 60 &&
>       now - activeAt >= (this.options.staleAfterMinutes ?? 20) * 60_000;

### 8. technique: Completion message requires evidence: the worker's READY command refuses without at least one evidence link, and the lane cannot be closed until a final answer is recorded.
file: `src/harness.ts`
> if (evidence.length === 0) throw new Refusal("READY needs at least one --evidence link (a PR, a receipt, a file)");

### 9. instance: One-voice rule: only the lead session talks to the human; worker and duty sessions route everything through the lead, which asks only for irreversible or product decisions. (unmeasured)
file: `prompts/lane-footer.md`
> 3. Never talk to the human directly. Every fact meant for them goes to the lead.
file: `prompts/lead.md`
> - Ask the human only for decisions that are irreversible or change the product; solve everything else.

### 10. technique: Autonomous work pull is admission-controlled: at most 3 open lanes and 2 starts per hourly run, no starts when 1-minute load exceeds core count or available memory is under 10%; an item failing twice becomes a human question.
file: `docs/hourly-loop.md`
> 3. Pull. Free slots = `--max-lanes` (default 3) minus open lanes, and at most `--max-starts` (default 2) per run. Nothing starts when the 1-minute load is above the core count (or `--max-load`) or available memory is under 10%
file: `docs/hourly-loop.md`
> A failed lane start uses up that slot and the loop moves on to the next item; after 2 failed starts the item becomes a question, so it never blocks the items behind it.
