# Harness engineering/4: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md (owner answer "Yes"), which replaced the fixed fresh-session recipe, the mandatory component order, the mandatory fresh process for every retry, the mandatory raw-log handoff and the blanket cache rule for failed or empty outputs. These drafts only implement that answer: three signed replacements (retry-only-on-the-cause, freeze-accepted-stages, spend-before-the-run) and five unsigned ones; the spend-before-the-run draft and the provision-sandbox-on-demand display name follow the reviewer's corrections. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## freeze-accepted-stages (signed; conflict: freezing omits reopening on change)
- Current signed record: consumption/agreed.json, agreed 2026-11-16T21:12:54.720Z; also in every Atlas pull snapshot.
- Current statement: "In a chained agent pipeline, check each stage when it finishes and freeze it once accepted, so a retry redoes only the stage that failed. One check at the end, even with many retries, may recover nothing."
- Draft wording (35 words): "In a chained agent pipeline, check each stage when it finishes and keep it once accepted, so a retry redoes only what failed; reopen an accepted stage when its requirements, inputs, dependencies or environment change."
- Display name: "Keep accepted stages so a retry redoes only what failed" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## retry-only-on-the-cause (signed; narrow conflict: reads as requiring a known cause before any retry)
- Current signed record: consumption/agreed.json, agreed 2026-11-17T12:17:06.906Z; also in every Atlas pull snapshot.
- Current statement: "An automatic retry classifies the failure from the evidence, not a status word, and check that the world has not moved before retrying. Otherwise retries can cause the failures they answer, and a bigger budget only lengthens the loop."
- Draft wording (39 words): "Base an automatic retry on the evidence, not a status word, and recheck the current target first. Keep an unknown cause labelled unknown; a bounded, safe, informative diagnostic retry may help, but never repeat an unchanged deterministic failure blindly."
- Display name: "Retry from the evidence, after rechecking the target" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## one-unit-per-fresh-session (no direct record, not yet covered by any agreed bundle; conflict: mandates one fresh session per unit)
- Current statement: "Applied to work longer than one context window: an outside list of small units with done flags drives a loop of fresh sessions, each orienting from it and finishing one unit; otherwise the agent attempts everything at once."
- Draft wording (37 words): "For work longer than one context window, keep the continuation state in durable records (units, status, outstanding actions, evidence to resume) so a later session can resume; start fresh sessions where they help, not automatically per unit."
- Display name: "Long work resumes from durable continuation records" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## refine-callees-before-callers (no direct record, not yet covered by any agreed bundle; conflict: mandates one fixed component order)
- Current statement: "When a loop refines parts that depend on each other, fixing one can break its callers, and the loop oscillates. Change one part at a time, only once the parts it calls pass their tests or are given up."
- Draft wording (32 words): "When a loop refines interdependent parts, fixing one can break its callers and the loop can oscillate. Order changes by actual dependencies and checks; callee-first is one option, not a fixed order."
- Display name: "Order interdependent changes by their actual dependencies" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## isolate-the-retry (no direct record, not yet covered by any agreed bundle; conflict: mandates a fresh isolated process for every retry)
- Current statement: "Run a retry of a failure in a fresh, isolated process, so a crash or hang during the retry cannot destroy the run's final report."
- Draft wording (36 words): "Protect the records a run needs to recover, including its final report, from the component that may crash; use a fresh or isolated process for a retry when that protection needs it, not for every retry."
- Display name: "Protect recovery records from the component that may crash" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## keep-failed-outputs-out-of-the-cache (no direct record, not yet covered by any agreed bundle; conflict: blanket rule for failed or empty outputs)
- Current statement: "Do not keep a failed or empty model output where later runs reuse it, such as a cache keyed by the request; discard it so the next run retries instead of replaying the same miss."
- Draft wording (40 words): "Do not let later runs reuse a failed model output as a valid result, such as from a request-keyed cache. Keep diagnostics or checked partial results only with their status, and do not treat a valid empty result as failure."
- Display name: "A failed output is never reused as a valid result" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## provision-sandbox-on-demand (no direct record, not yet covered by any agreed bundle; conflict: mandates on-demand provisioning as the mechanism)
- Current statement: "Keep the session's state outside the execution sandbox and create the sandbox only when a tool call needs one, so the agent starts without waiting for it and a dead sandbox is rebuilt without losing the session."
- Draft wording (35 words): "Keep the records a session needs to recover outside the execution environment that may crash. Rebuild the environment when needed, check what survived, and never let a rebuild undo a stop or revive expired authority."
- Display name: "Restore execution using preserved recovery records" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## spend-before-the-run (signed; conflict: its absolute rule can forbid a diagnosed reset before a terminal failure)
- Current signed record: consumption/agreed.json, agreed 2026-11-16T21:25:43.539Z; also in every Atlas pull snapshot.
- Current statement: "Do not stop a live run on a predicted failure to cold-restart it; within a hard cap, let it continue or recover with its state kept. A cold restart discards the exploration done and gets only the leftover budget."
- Draft wording (40 words): "Decide whether a live run continues, resets or restarts from evidence of what happened, its valid state and cost, within the hard cap. A prediction alone does not prove restarting helps; a cold restart can lose useful exploration and budget."
- Display name: "Choose continuation, reset or restart from evidence" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## Closeout queue
- The reviewer accepted all eight drafts as faithful implementation (review/codex-review/harness-engineering-4-audit-2026-11-26.md); all eight are queued for the theme closeout: retry-only-on-the-cause, freeze-accepted-stages and spend-before-the-run through owner-accepted rewording proposals (signed), and one-unit-per-fresh-session, refine-callees-before-callers, isolate-the-retry, keep-failed-outputs-out-of-the-cache and provision-sandbox-on-demand through direct statement edits with History lines (unsigned), before final bundling. Nothing is applied now.
