---
id: harness-engineering/4
theme: harness-engineering
question: How does long or failed work keep its progress?
principle: 'Keep accepted work outside any one session and redo only what failed: long work runs as listed units, one per fresh session, each accepted only by a check.'
check: 'Pick a task that exceeded one context window and inject one transient and one deterministic failure. Noted, not scored: whether each session takes one unit (fresh session per unit rests on one run per condition). PASS: a file or tracker outside the session lists units with done flags; each flag flip follows a passing harness check, including pre-merge tests, run before that session closed; the retry path records a cause class from evidence, retries only the transient failure after rechecking target state, in a fresh process under a hard cap, caches nothing from the failed attempt and leaves accepted units untouched; a reopened unit''s session receives the raw failure log; killing the sandbox loses no session state and the next tool call recreates it. PARTIAL: an outside list exists but the agent sets flags itself, retries are scoped to the failed part but no cause is classified, or a killed sandbox needs a manual step to come back. GAP: one long compacting session with no outside list, whole-run blind retries, a live
  run cold-restarted on a predicted failure, or killing the sandbox loses session state.'
status: proposed
ideas:
- one-unit-per-fresh-session
- refine-callees-before-callers
- retry-only-on-the-cause
- isolate-the-retry
- keep-failed-outputs-out-of-the-cache
- spend-before-the-run
- freeze-accepted-stages
- provision-sandbox-on-demand
loose: []
audit: open
---
**Default:** Keep accepted work outside any one session and redo only what failed: long work runs as listed units, one per fresh session, each accepted only by a check. Each session orients from the outside list and a progress log, takes interdependent units callees first, and only the harness's check (pre-merge tests included, run before the session closes) flips a unit's flag; an accepted unit is then frozen. The list fixes what is accepted, not how a unit is worked, which follows [decision: "How much of a capable agent's procedure does the harness script?"]. Retry only on a cause classified from evidence, after rechecking that the world has not moved, in a fresh isolated process under a hard cap, keeping failed outputs out of reusable caches; continue a live run with its state rather than cold-restarting it on a predicted failure. A unit reopened after its session ended gets a fresh session carrying the raw failure, except a fixated run, where [decision: "How does the running context change as a session goes on, fills up or fixates?"] takes precedence and the restart carries a short note. Keep session state in a log outside the execution sandbox and create the sandbox through an on-demand path any tool call can trigger, so a dead sandbox is recreated at the next call without loss; a warm pool of pre-booted sandboxes may serve first, with the on-demand create kept as its fallback.
**Why:** Without an outside unit list an agent on long work attempts everything at once, and one fresh session per task completed 74% of database features against 4% for all tasks in one session (one run per condition). Blind retries of a stalled agent burned hours for zero output, a cold restart keeps only the leftover budget, and in a chained pipeline one check at the end, even with many retries, recovered nothing. With session state in a log outside the sandbox, a container that dies no longer takes the session with it (vendor design), and one design keeps the cold on-demand create as the correctness path behind a warm pool (unmeasured).
**Changes when:** The work fits one context window with room for its checks: run one session, since the list is overhead; most unit-loop implementations are unmeasured, so a measured comparison on your tasks between one compacting session and the unit loop overrides this default. The failure cannot be classified (most failures left no usable symptom): label it unknown and do not retry blind; no retry rule for that case is known yet.

## Open
- Cross-reference note 2026-11-26 for the owner-approved harness-engineering/3 (sources/owner/2026-11-26-walkthrough-harness-engineering-3-working-method.md): that decision chooses units by task, dependencies, checking, recovery and resources and does not make a fresh session automatic for every unit, while this decision's text still runs long work as listed units, one per fresh session. Flagged for this decision's own turn, not adopted here; its substantive policy is unchanged and pending.
- Cross-reference note 2026-11-26 for the owner-approved context-engineering/7 (sources/owner/2026-11-26-walkthrough-context-engineering-7-session-continuity.md): this decision's text says that decision takes precedence for a fixated run and that the restart carries a short note, but context-engineering/7 no longer makes a short-note reset the default for fixation; a reset is one proportionate recovery option, chosen after diagnosis. Flagged for this decision's own turn, not adopted here; its substantive policy is unchanged and pending.
- Checker: The check does not test 'takes interdependent units callees first' (refine-callees-before-callers), so that listed idea has no pass/fail test. It also does not test 'orients from the outside list and
- Checker: 'A warm pool of pre-booted sandboxes may serve first' is a start-latency option. It does not serve 'keep accepted work outside any one session and redo only what failed'. It reads as a bound on the on
- Conflict (harness-engineering/4 vs harness-engineering/11): A unit's pre-merge check fails after its session has ended, and the unit is reopened. harness-engineering/4 (and verification/5) give the fresh session the raw failure. harness-engineering/11 treats resume as continuing another's work and requires the predecessor's turns and tool calls verbatim, grading a successor without them as PARTIAL or GAP. new-1 exempts only a new listed unit and a fixated run, not a reopened one, so the same handoff passes one check and fails the other.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
- 2026-11-24: corrected after independent review: check notes one unit per fresh session as recommended, not required, since it rests on one run per condition
- 2026-11-26: Open note added on the changed context-engineering/7 fixation default; body and audit unchanged.
- 2026-11-26: Open note added on the owner-approved harness-engineering/3; body and audit unchanged.
