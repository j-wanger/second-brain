---
name: Run the whole quick suite on every change; gate only slow tiers by path
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Skip CI only for docs-only changes; run the whole quick suite on every code change, and use path rules only to add slow tiers, testing the scoper itself. A hand-kept per-file path map would miss tests outside the change.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: scripts/ci-scope.sh and tests/ci-scope.test.ts; long runs, crash kills and mutation run nightly and before release; the per-file risk is the note's judgment
- notes/items/gh-nirecom-agents.md: stem matching plus a model-chosen tier still missed repo-wide tests, with no full-suite CI run behind it (the case to avoid, inferred)
- notes/items/nodejs-org-api-test-html.md: import-graph or coverage selection misses tests that build paths in pieces, read files as text or fail on one platform; put those in an always-run set (inferred)

## History
- 2026-11-16 b37: created from agent-autoloop
- 2026-11-16 b37: Sources line from nirecom agents
- 2026-11-16 b39: Sources line added from the Node.js test runner docs
