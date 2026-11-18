---
type: feature
name: "A pre-push scan blocks identity words and machine paths"
project: nana-pi
status: built
implemented_in: ["packages/nana-pack/bin/leak-scan.mjs", "packages/nana-pack/lib/leak-scan.mjs", "scripts/identity-scan.mjs", "identity-scan.config.json"]
governed_by:
  - {concept: keep-private-values-out-of-context, status: met, how: "Hits are reported as counts and word indexes with fixed diagnostics, never the matched text, so the scan does not put the private value back into the agent's context.", check: "packages/nana-pack/tests/leak-scan.test.mjs"}
  - {concept: guard-fails-closed, status: met, how: "Content the scanner cannot read counts as a visible skip that exits 1, and unavailable config, refs or git exit 2.", check: "packages/nana-pack/tests/leak-scan-cli.test.mjs"}
  - {concept: guard-the-boundary-out-of-reach, status: partial, how: "It runs as a git pre-push hook before the push leaves the machine, but git push --no-verify skips it.", check: "packages/nana-setup/tests/pre-push.test.mjs"}
  - {concept: exceptions-retire-by-check, status: partial, how: "Each identity allowlist entry is pinned by hand with path, counts, reason and a manifest-backed pin, so a changed file voids it; no entry states when it retires.", check: "packages/nana-pack/tests/identity-scan.test.mjs"}
---
A pre-push hook scans the pushed range's changed blobs, names and metadata for identity words and machine paths and blocks on a hit or unread content; identity-scan checks tracked files against an allowlist.

## Gaps
- guard-the-boundary-out-of-reach: the hook can be skipped by the pusher.
- exceptions-retire-by-check: allowlist entries have no exit condition.

## History
- 2026-11-18: created from the nana-pi capability model
