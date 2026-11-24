---
id: agent-memory/7
theme: agent-memory
question: How do runs become reusable lessons, and how far may a lesson reach?
principle: Distil runs, failures with their fixes included, into lessons stating the class behind them and where they must not fire, and test them against the raw runs.
check: 'Sample 10 stored lessons and the distillation job''s input. Met: the input includes failed runs with their fixes; each lesson states its class, where it must not fire and its source run ids; the lesson set was scored on the eval against serving the raw runs; every lesson applied across tasks cites independent cases from at least two tasks and passed the instruction-change acceptance. Partial: lessons are stored as single cases or without exclusions, or were never tested against raw runs. Gap: a lesson from one case became a shared rule, prompt or skill. Not applicable: the product stores no lessons.'
status: proposed
ideas:
- induce-routines-from-successes
- lesson-states-the-class-not-the-case
- lesson-reach-needs-independent-cases
loose: []
from:
- agent-memory/9
audit: passes
---
**Default:** Distil runs, failures with their fixes included, into lessons stating the class behind them and where they must not fire, and test them against the raw runs. One case earns a local note; a rule shared across tasks needs independent cases from more than one task, with replays, child runs and clones of one setup counted as one. A lesson changes behaviour, so it is steering rather than a memory fact: it passes [decision: "Who may write the instructions, config and code an agent loads to steer itself?"] and [decision: "What evidence accepts a candidate change?"], and never weakens a safety or boundary control ([decision: "What wins when the automated improvement loop and a safety control disagree?"]).
**Why:** Memory kept the revealed case and almost never the class name, so it passed practice and failed unseen siblings, and skills from successes alone scored lower than with failures added. Organized lessons can pay well: a self-curated cheatsheet lifted several tasks sharply.
**Changes when:** The reader model is small: distilled lessons fell below no memory with a 4B model. Hand-written principles or plain feedback beat distilled lessons on your eval (seven hand-written principles beat agent-written trace rules; a stronger model learned the rule from feedback alone): use those instead.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
