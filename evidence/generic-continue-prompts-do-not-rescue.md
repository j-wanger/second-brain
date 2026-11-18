---
name: "A generic continue prompt marks a failing run; it does not rescue it"
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
A generic "please continue" prompt sent to a stalled agent marks a run that is failing; it does not rescue it. Runs that succeed rarely need one.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: a container-escape eval's transcript analysis counts "please continue" prompts per outcome as a misconfiguration check; the result is the finding continue-prompts-only-on-failures

## History
- 2026-11-18 c: demoted from idea generic-continue-prompts-do-not-rescue: "A generic 'please continue' prompt ... marks a run that is failing; it does not rescue it" is an observed result from one transcript analysis; it supports retry-only-on-the-cause's "classifies the failure from the evidence" against cause-blind nudges.
