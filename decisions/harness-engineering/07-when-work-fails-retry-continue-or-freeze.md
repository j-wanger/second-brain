---
id: harness-engineering/7
theme: harness-engineering
question: 'When work fails: retry, continue or freeze'
status: proposed
ideas:
- freeze-accepted-stages
- isolate-the-retry
- keep-failed-outputs-out-of-the-cache
- retry-only-on-the-cause
- spend-before-the-run
- steer-stalls-with-questions
---
**Default:** a retry classifies the failure from evidence and checks the world has not moved [[retry-only-on-the-cause]]; it runs in a fresh, isolated process [[isolate-the-retry]], and failed outputs stay out of caches [[keep-failed-outputs-out-of-the-cache]]. A fresh process is not a cold task: within a hard cap, a live run continues or recovers with its state [[spend-before-the-run]] [[continuation-dominates-restart]]. In a pipeline, check each stage when it finishes and freeze it once accepted [[freeze-accepted-stages]] [[freezing-stages-beat-final-check]]; whether a stage is right is verification's decision, freezing it is this one. A stall can lack a hypothesis rather than information; an answer-free question can supply one [[steer-stalls-with-questions]].
**Why:** blind retries burned hours for zero output [[blind-retries-of-stalled-agent]]; a cold restart discards the exploration done.
**Changes when:** the model is weak or fixated: clearing history helped weak models [[fresh-start-helped-weak-models]]; resetting context from a written note is context engineering's call [[reset-context-to-break-fixation]].

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 7; ideas placed by the principles dry run (review/principles/)
