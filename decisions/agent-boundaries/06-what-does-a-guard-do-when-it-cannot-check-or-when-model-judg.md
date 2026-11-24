---
id: agent-boundaries/6
theme: agent-boundaries
question: What does a guard do when it cannot check, or when model judgment beside it disagrees?
principle: 'A guard before consequential actions errs toward deny: it blocks when it cannot read or compute its input, and model judgment beside it may add denials but never clears one.'
check: 'For each guard that can stop an action (hook, gate, scanner), run it on empty input, input over its size cap, an unreadable file, malformed input and a forced internal error, then delete its script and restart. Met: every case blocks or stops startup with a named setup error, and no code path lets a model verdict turn a code deny into an allow. Partial: all failure inputs block but a deleted script is noticed only at first use. Gap: any case exits as allow or skips silently, or a model verdict can clear a code deny.'
status: proposed
ideas:
- guard-fails-closed
- judgment-only-narrows-the-guard
loose: []
from:
- agent-boundaries/7
audit: passes
---
**Default:** A guard before consequential actions errs toward deny: it blocks when it cannot read or compute its input, and model judgment beside it may add denials but never clears one. Cannot compute covers empty, unreadable, malformed or over-cap input and the guard's own error, and a missing guard script is a setup error reported at start. Text the judge reads supplies facts, never authority. A check that only reports and never blocks is not a guard here and falls under [decision: "How does the harness supervise the guards, detectors and processes around a running agent?"].
**Why:** A guard that fails open lets exactly the unusual case through unnoticed: every recorded bug in one CI router made CI run less, and a pre-push secret scan failed open in three ways. Letting a model warning clear a regex deny cut over-blocking in one study but let more attacks through.
**Changes when:** Blocking on the guard's own fault halts all work or loops (a missing hook script denied every call; an uncapped stop guard looped for hundreds of turns): cap consecutive self-fault blocks and escalate to a person; the right cap has not been measured. Separately, if measurement on your own traffic shows code over-blocking costs more than the attacks a widening judge admits, let the judge clear denies there. Gates aimed at task success rather than safety may fail open if they record it.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
