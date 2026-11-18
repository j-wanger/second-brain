---
name: Swapping the agent harness completed no more chains
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence-}
---
Under three other agent harnesses, four models completed no more chains than under a minimal baseline scaffold, on a 58-chain subset with one attempt per arm.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: Codex CLI, OpenHands SDK and pi against mini-swe-agent; the tool budget could not be enforced inside the harnesses; an interval covering zero is not equivalence

## History
- 2026-11-17 b113: created from the BOBA-bench repository
