---
name: A generic continue prompt marks a failing run; it does not rescue it
aliases: [please continue nudge, continue prompts]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations: []
status: dropped
demoted_to: generic-continue-prompts-do-not-rescue
---
A generic "please continue" prompt sent to a stalled agent marks a run that is failing; it does not rescue it. Runs that succeed rarely need one.

## Implementations
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: a container-escape eval's transcript analysis counts "please continue" prompts per outcome as a misconfiguration check; the result is the finding continue-prompts-only-on-failures

## History
- 2026-11-17 f-b107: created (verifier b107, log 15370): the b107 store_gap said no idea covers generic continue prompts, so the outcome is new; continue-prompts-only-on-failures moved here from retry-only-on-the-cause
- 2026-11-18 c: demoted to finding generic-continue-prompts-do-not-rescue on retry-only-on-the-cause: "A generic 'please continue' prompt ... marks a run that is failing; it does not rescue it" is an observed result from one transcript analysis; it supports retry-only-on-the-cause's "classifies the failure from the evidence" against cause-blind nudges.
