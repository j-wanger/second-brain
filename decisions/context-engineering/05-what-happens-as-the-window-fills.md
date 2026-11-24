---
id: context-engineering/5
theme: context-engineering
question: What happens as the window fills
status: proposed
ideas:
- learn-the-context-policy
- one-fullness-measure-for-context-actions
- persist-state-before-context-loss
- reset-context-to-break-fixation
---
**Default:** While the window holds, keep raw history; masking and summaries both scored below it in one setup [[context-management-lost-to-raw-once]]. Every reaction to fullness reads one shared measure [[one-fullness-measure-for-context-actions]]. Before anything is dropped, the agent writes what must survive to durable storage [[persist-state-before-context-loss]]. On a run fixated on a hypothesis or subtask past its use, clear the context and restart from a short note, keeping the environment [[reset-context-to-break-fixation]] and accepted stages [[freeze-accepted-stages]].
**Why:** In the hardest cell of a stress probe, rules stated as asides did not survive one compaction [[aside-rules-lost-in-compaction]]. With split measures, tool output was cut while compaction never fired, and the agent stalled [[split-fullness-measures-dead-zone]]. Compaction keeps the work driving a fixation.
**Changes when:** A stream of tasks in one place lets a learned policy pay back. Self-edited context beat summary compaction on only one of two benchmarks [[self-edited-context-results]], and learned per-repo context paid back only after several tasks [[learned-context-pays-after-six-tasks]].

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 5; ideas placed by the principles dry run (review/principles/)
