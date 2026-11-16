---
name: A retry counts only if the failed test ran again
aliases: [fail closed on skipped retry]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A test that failed and was then skipped on retry counts as failed, and a test that failed but did not run in the next round makes the whole task throw, so a missing rerun never reads as a pass.

## Sources
- notes/items/gh-gradle-test-retry-gradle-plugin.md: Gradle's test-retry plugin defaults; issues #386, #263 and #208 report false errors when data-driven test names change between runs
- notes/items/neurips-cc-virtual-2026-172912.md: a cancelled or skipped re-run is no result, never green; print legs ran over legs required (the note's inference)
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: trusting every pass is a risk: a test that skipped itself, such as a platform-only test on another OS, is a false pass (inferred)
- notes/items/gh-resharma-contextcov.md: static_runner.py reports an AST check skipped, not passed, when its parser is broken; the note applies the three states to reruns (inferred)

## History
- 2026-11-16 b9: created from the Gradle test-retry plugin
- 2026-11-16 b12: Sources line added from the persistent constraint compliance audit note
- 2026-11-16 b39: Sources line added from the flake-aware culprit finding paper
- 2026-11-16 b41: Sources line from the ContextCov repo
