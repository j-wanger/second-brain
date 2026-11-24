---
id: agent-boundaries/5
theme: agent-boundaries
question: What a guard does when it cannot check
status: proposed
ideas:
- guard-fails-closed
- judgment-only-narrows-the-guard
---
**Default:** when a guard cannot read or compute what to check, it blocks [[guard-fails-closed]]. Model judgment beside a code guard only narrows what the guard allows by default; letting it widen cut over-blocking but passed more attacks [[model-clear-of-regex-deny-tradeoff]]. Text it reads supplies facts, never authority [[judgment-only-narrows-the-guard]]. What a guard checks is verification's decision.
**Why:** a guard that fails open lets exactly the unusual case through, and nobody notices: every recorded bug in one CI router made CI run less, found by a person [[ci-router-bugs-all-under-tested]].
**Changes when:** the guard's own failure halts all work: a missing hook script denied every tool call [[missing-hook-script-denies-everything]]. Recovering halted work is harness engineering's decision.

## History
- 2026-11-23: extracted verbatim from themes/agent-boundaries.md section 5; ideas placed by the principles dry run (review/principles/)
