---
name: "Check every agent runtime a wrapper drives with one scripted session"
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
When one wrapper drives several agent runtimes, run each through the same scripted session that exercises every primitive it offers, such as reject, allow once, allow always, web search and parallel subagents, and compare them step by step.

## Sources
- sources/repos/slopus__happy.md: a 24-step linear session against a fixture todo project labels what each step tests, so different agents can be compared step by step (unmeasured)

## History
- 2026-11-18 c: demoted from idea run-each-runtime-through-one-scripted-session: Fails (4): running 'the same scripted session that exercises every primitive' and comparing 'step by step' is a specific way to 'check a setting by the behaviour it changes' across runtimes.
