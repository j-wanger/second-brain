---
name: Hold every compared harness to the same turn cap
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Give every compared harness the same turn limit by whatever mechanism it allows (a native flag, an aborting extension, or truncation after the fact), and count a trial hitting it as a failure, tokens kept.

## Sources
- sources/repos/rbartoli__harnesstax-replication.md: agents/turn_cap.ts.tmpl and README.md; 100 turns, one turn being one model response with its tool calls (unmeasured)

## History
- 2026-11-18 b151: created from the harnesstax-replication repo study
