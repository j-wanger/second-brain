---
name: Check every agent runtime a wrapper drives with one scripted session
aliases: [runtime conformance session, exercise flow across agents]
kind: process
parent: null
io: {input: a wrapper or client that drives several agent runtimes, operation: "run each runtime through the same linear scripted session that exercises every primitive it offers, on a fixture project", output: step-by-step comparison of how the runtimes behave}
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: overlaps, why: "shared: agent runtimes differ under one wrapper; differs: that idea is about guards failing open, this one is a test session covering every primitive, not only guards"}
status: dropped
demoted_to: run-each-runtime-through-one-scripted-session
---
When one wrapper drives several agent runtimes, run each through the same scripted session that exercises every primitive it offers, such as reject, allow once, allow always, web search and parallel subagents, and compare them step by step.

## Implementations
- sources/repos/slopus__happy.md: a 24-step linear session against a fixture todo project labels what each step tests, so different agents can be compared step by step (unmeasured)

## History
- 2026-11-18 f-b156: created (verifier b156, log 20824): b156's store_gap said no idea covers conformance-testing one wrapper across several agent runtimes, which makes the outcome new, not a technique under guard-survives-runtime-change; the Happy item moved here from scripted-flow-over-agent-primitives, now dropped
- 2026-11-18 c: demoted to technique run-each-runtime-through-one-scripted-session on check-a-setting-by-its-effect: Fails (4): running 'the same scripted session that exercises every primitive' and comparing 'step by step' is a specific way to 'check a setting by the behaviour it changes' across runtimes.
