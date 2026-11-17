---
name: Tools' docs disagree with their code
aliases: [wiki versus code, summary repeats the docs]
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
Read against code, tools' docs were wrong: a wiki on its window (60 vs 45 days) and routing; a scanner scans the newest 50 commits where its docs say none; a rerun action runs 5 times, not 10.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: Go's watchflakes wiki against cmd/watchflakes
- notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md: ggshield's integration docs say pushes over 50 commits are not scanned; the code keeps and scans the newest 50
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: Firefox docs say Confirm Failure runs a test 10 times; the code passes --repeat=4 for one test (5 runs) and --repeat=2 for a directory (3 runs)
- notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md: the CI guide lists 5 PR jobs; the job file has 11
- notes/items/doi-org-10-1145-2771783-2771784.md: Ekstazi's paper tracks data-file reads, but the shipped default tracks only class files and skips a failing test next run unless a flag is set
- notes/items/nx-dev-docs-concepts-sync-generators.md: CI enforcement documented, skipped in code
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: README says the commit check flags long subjects; code does not
- notes/items/arxiv-org-abs-2601-00753.md: the replication package diverges from the paper: a looser plan regex, no temporal split, other ghosting numbers, and a pipeline that cannot run as shipped
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: Node's fs docs say recursive removal retries on failure, yet with maxRetries 0 it retries nothing; on Node 23+ POSIX the default 100 ms delay waits zero seconds (read in source, not run)

## History
- 2026-11-16 b8: created from Go's watchflakes
- 2026-11-16 b8: Sources line from the ggshield pre-push reference; statement widened to cover both tools (same batch)
- 2026-11-16 b9: Sources line from the Treeherder Confirm Failure note; statement widened to a third tool (broken-commit rule dropped for room; still in the Go Sources line)
- 2026-11-16 b9: Sources line from the rustc-dev-guide CI page; statement unchanged
- 2026-11-16 b35: Sources line added from the Ekstazi paper
- 2026-11-16 b39: Sources line added from the Nx sync generators docs
- 2026-11-16 b41: Sources line from the Orca reviewer-gates post
- 2026-11-16 b41: Sources line from the agent PR review-effort paper
- 2026-11-17 b78: Sources line from the Node fs.rm docs study
