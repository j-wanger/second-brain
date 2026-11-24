---
id: context-engineering/7
theme: context-engineering
question: How does the running context change as a session goes on, fills up or fixates?
principle: Append to history and never silently rewrite what the model saw; drop or compact context only as an explicit step, after writing what must survive to durable storage.
check: 'From the product''s own loop, capture the assembled prompt at two consecutive turns and around one compaction or drop, and from logs take one run stopped for repeating itself; if a host harness owns compaction, check only what the product writes. Met: bytes above the append point are identical across turns, one token count drives both truncation and compaction, a durable write of state is logged before each drop or compaction, and the fixated run restarted from a short note in the same environment with its trigger logged. Partial: the prefix is stable but fullness measures differ, no persist step precedes a drop, or resets happen with no logged trigger. Gap: earlier content is rewritten in place (timestamps, reordered tools, edited turns), context is dropped with nothing persisted, or fixated runs are only compacted and continue.'
status: proposed
ideas:
- stable-prefix-for-cache
- model-history-changed-only-where-content-enters
- keep-own-reasoning-in-turn-history
- vary-repeated-context
- one-fullness-measure-for-context-actions
- persist-state-before-context-loss
- learn-the-context-policy
- reset-context-to-break-fixation
loose: []
audit: passes
---
**Default:** Append to history and never silently rewrite what the model saw; drop or compact context only as an explicit step, after writing what must survive to durable storage. Keep the prefix byte-stable with deterministic serialization, clean content where it enters, replay a reasoning model's earlier reasoning where its format expects it, and vary phrasing only in newly appended entries. Drive truncation and compaction from one shared fullness measure set from the measured effective context length. When a run fixates (pursues one hypothesis or subtask past its use), reset to a fresh context from a short written note in the same environment instead of compacting, and log the trigger and outcome; for a fixated run this takes precedence over the full-trace handoff in [decision: "What does an agent continuing another's work receive?"], which governs a successor to work that is not fixated.
**Why:** A change near the top breaks the prefix cache for everything after it, and with split fullness measures tool output was cut while compaction never fired and the agent stalled. Rules stated as asides did not survive one compaction, and compaction keeps the in-progress work that drives fixation, so a reset rather than a compaction breaks it.
**Changes when:** A stream of tasks in one place lets a learned policy pay back (about six tasks per repo in one study): it may replace the fixed fullness threshold, never the ban on silent rewrites. The model in use is strong: clearing a debug loop's history helped weak models, not strong ones, so keep the fixation reset only if a with/without test on that model favours it; otherwise the successor gets the full trace. Two failed corrections on one issue is a common but unmeasured reset trigger; replace it once logged resets show a better one.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
