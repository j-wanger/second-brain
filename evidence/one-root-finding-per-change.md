---
name: Cut one root dead-code finding per change, with its whole chain
kind: technique
attached_to:
  - {to: small-shards-localize-failures, as: technique}
---
Dead-code findings come in chains: one unreached file makes everything below it look unused. Make each change cut one root finding with its chain, so the change stays small without paying review and CI per export.

## Sources
- notes/items/ona-com-stories-knip-automation.md: proposed from Knip's docs on finding chains; unmeasured
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: liveness spreads from live binaries through their dependencies, so a dead binary and its dead libraries go in one change

## History
- 2026-11-16 b40: created from Ona's Knip automation post
- 2026-11-16 b40: Sources line from Google's Sensenmann post
