---
name: "Strip targets from a model judge's packet"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before a model judge scores, copy its input packet with every target or current-score key stripped, record the stripped packet's hash with the result, and refuse score imports lacking that record.

## Sources
- notes/items/gh-peteromallet-desloppify.md: runner_packets.py; keys containing 'target' or ending '_score' dropped, sha256 kept as provenance; not run

## History
- 2026-11-16 b69: created from Desloppify
