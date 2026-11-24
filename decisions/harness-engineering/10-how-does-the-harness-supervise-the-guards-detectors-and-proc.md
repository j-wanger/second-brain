---
id: harness-engineering/10
theme: harness-engineering
question: How does the harness supervise the guards, detectors and processes around a running agent?
principle: 'Supervise running work from outside its loop: treat a guard''s or detector''s silence as failure and verify each setting by its observed effect.'
check: 'Disable each guard and detector in turn and flip each setting. PASS: a stopped or broken guard raises a signal outside the agent''s loop that reaches a person without them opening the project, each setting has a test asserting its effect (e.g. a write actually blocked) rather than its value, and helper processes have a cap and idle shutdown. PARTIAL: signals appear only when someone next opens a session there, or some settings are checked by value. GAP: a guard can stop running with no signal.'
status: proposed
ideas:
- no-silent-failure
- stall-detector-outside-the-loop
- turn-end-is-not-work-end
- judge-liveness-by-process-identity
- descendant-holds-the-handle
- third-party-marker-shows-start-only
- check-agent-config-in-code
- check-a-setting-by-its-effect
- bound-helper-process-footprint
loose: []
from:
- harness-engineering/13
audit: passes
---
**Default:** Supervise running work from outside its loop: treat a guard's or detector's silence as failure and verify each setting by its observed effect. Check agent configuration with deterministic code, and close a session only after its pending work is checked. Judge liveness by pid plus start time and by which descendant holds a handle, and read another party's marker as proof only that its work started, with completion judged under [decision: "What counts as evidence for a verdict?"]. Cap what helper processes such as language servers hold and stop them when idle, restarting on demand.
**Why:** A detector inside a parked loop cannot fire, one plan mode advertised safety yet blocked no writes, and an off switch wired as one term of an OR had no effect. Helpers such as language servers keep holding memory and files after the agent moves on.
**Changes when:** Cold start breaks correctness for a helper (a cold Kotlin language server missed results in one dated run): pre-warm that helper instead of idle-stopping it. No condition is known that relaxes the silence rule; its evidence is thin, and it holds because the failures it prevents are silent.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
