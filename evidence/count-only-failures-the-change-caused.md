---
name: Count only failures the change caused
kind: technique
attached_to:
  - {to: small-shards-localize-failures, as: technique}
---
When testing a change, ignore failures that predate it on the base and recently flaky tests, so only failures the change caused count against it.

## Sources
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Google's Rosie; the note warns that silently skipping flaky tests can hide real failures
- notes/items/gh-nirecom-agents.md: bin/run-tests-baseline re-runs each failing test alone on the branch, then at the merge base in a separate worktree; only failures classed as broken hold the step
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: failures also seen on the target branch are shown apart from those unique to the PR
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: rerun the failing test on the base commit to separate 'your diff broke this' from 'already broken' (unmeasured)

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post
- 2026-11-16 b16: Sources line from the computational-resources flaky-test study; statement unchanged
- 2026-11-16 f-b16: computational-resources flaky-test Sources line removed (verifier b16: the note advises against adding a throttled CI leg at all; it shares the rationale but does not ignore base-predating or flaky failures)
- 2026-11-16 b37: Sources line from nirecom agents
- 2026-11-16 b40: Sources line from Slack's flaky-test post
- 2026-11-16 b45: Sources line from dotnet Build Analysis Known Issues
- 2026-11-16 f-b40: Sources line from slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression removed (verifier b40, log 5759): Rules A and B are the note's design for a project's CI records, held as an applies line
- 2026-11-16 b48: Sources line added from Tian Pan's flaky-tests post
