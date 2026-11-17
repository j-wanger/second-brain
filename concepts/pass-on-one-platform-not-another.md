---
name: A pass on one platform says nothing about another
aliases: [platform-hidden bug, local green, target-only failure]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: holdout-matches-the-claim, type: borrows_from, why: "a pass supports a claim only as wide as the environments it ran in, as a score supports one only as wide as its held-out set"}
---
A pass on one platform does not show the code works on another: a wrong form can be valid where it was checked and fail only on the target. Check on each target, or make the local platform fail alike.

## Implementations
- notes/items/gh-nodejs-node-issues-31710.md: a raw absolute path is a valid relative URL on macOS and Linux, so path imports pass there and fail only on Windows; one repo lost four rounds to it

## History
- 2026-11-16 b46: created from Node issue 31710; no idea covered a check that passes on the development platform and fails on the target (key-pass-by-environment, a technique on bind-check-to-hash, was the nearest)
- 2026-11-16 b63: inherited-stdin-hang-windows-only (evidence+) attached from Node issue 56537; statement unchanged
- 2026-11-17 b77: refined with uv's setup-dev-drive script; statement unchanged
- 2026-11-17 b78: posix-pass-hid-windows-regression (evidence+) attached from Vitest issue 11901; statement unchanged
- 2026-11-17 f-b77: verifier b77 (log 11842): uv runner-layout line moved to the new idea hosted-runner-layout-not-a-contract; one platform changing is not one platform differing from another; statement unchanged
