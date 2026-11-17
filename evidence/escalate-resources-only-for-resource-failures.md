---
name: Raise container resources on retry only for resource failures
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Classify an infrastructure failure from its exception chain before retrying; only resource failures (out of memory, image pull, scheduling) double the resource factor, capped, and unknown errors count as resource so new failure modes still escalate.

## Sources
- sources/repos/OpenHands__benchmarks.md: failure_classifier.py; earlier every retry doubled resources though many failures were protocol, model or session errors; unmeasured

## History
- 2026-11-17 b100: created from the OpenHands benchmarks repo study
