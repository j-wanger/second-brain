---
name: Run the full suite once, on the exact commit that lands
aliases: [cheap per-push subset, auto build on the merge commit]
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Every push runs a cheap subset; the full matrix runs once per merge, on the exact merge commit that becomes main. Code checks that every per-push job is also a blocking merge job, so nothing merges red.

## Sources
- notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md: Rust's PR and auto builds; a serial merge queue caps throughput at about 10 merges a day; skipped checks such as doc links fail late, in the queue
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: Datadog excludes the default branch from skipping, so main always runs the full suite; commits over 5,000 files run everything
- notes/items/doi-org-10-1145-3302424-3303970.md: SubmitQueue lands a change only if every build step passes on HEAD plus the changes ahead of it, in one logical queue
- notes/items/docs-mergify-com-merge-queue-two-step.md: vendor how-to: cheap checks on every push, expensive checks once queued on a temporary branch of main plus the queued PRs; main moves only after they pass; no risk data

## History
- 2026-11-16 b9: created from the rustc-dev-guide CI page
- 2026-11-16 b35: Sources line added from the Datadog Test Impact Analysis docs
- 2026-11-16 b39: Sources line added from Mill's selective-testing post
- 2026-11-16 b44: Sources line added from the SubmitQueue paper
- 2026-11-16 f-b39: Mill Sources line removed (verifier b39, log 5525): Li accepts breaks reaching main and reverts them, a different policy; now its own technique select-before-merge-revert-after
- 2026-11-16 b65: Sources line from Mergify's two-step CI docs
