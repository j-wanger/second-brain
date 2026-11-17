---
name: A retry changes the verdict, never the record of the first failure
aliases: [record before re-running]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Every failure goes to the reports before any retry, and a passing retry changes only the verdict, so the first-round failure stays visible as a flake.

## Sources
- notes/items/gh-gradle-test-retry-gradle-plugin.md: Gradle's test-retry plugin; the README says retry alone is not a fix and must go with tracking and fixing flakes (unmeasured)
- notes/items/gh-ctrf-io-github-test-reporter.md: the reporter keeps only the latest attempt's artifact, so a re-run looks clean (case to avoid); its model keeps attempts apart from final results
- notes/items/gh-ukgovernmentbeis-inspect-ai.md: each sample record keeps failed attempts in error_retries, not overwritten, with the limit hit and why
- notes/items/arxiv-org-abs-2607-09345.md: proposed by the note: latest attempt can stay the verdict if the earlier failing attempt is kept as flake evidence
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: silently passing on retry without a record lets flakes pile up (the note's judgement)
- notes/items/gh-mictx-spec-harness.md: runs.jsonl appends every verify attempt while the gate reads only the latest record
- notes/items/arxiv-org-abs-2610-39241.md: a green re-run must not erase the first attempt's failed files; judge the re-run against the same required list, a missing leg red (inferred)
- notes/items/gh-gotestyourself-gotestsum.md: every attempt stays in the record, and a rerun report writes one sorted line per rerun test, such as 3 runs, 1 failures
- notes/items/arxiv-org-abs-2003-11772.md: Travis erased the original result on restart, so the authors needed a live crawler to see restarts at all (the case to avoid)
- notes/items/gh-mikepenz-action-junit-report.md: check_retries turns a red green and records the failure only in an opt-in table; read in code, a fail-then-pass can vanish (avoid, unverified)
- notes/items/gh-python-cpython-pull-108896.md: regrtest copies first-run failures into rerun_bad before clearing them, and reports the state as FAILURE then SUCCESS
- notes/items/tianpan-co-blog-2026-07-02-flaky-tests-poison-agent-loops.md: retry with attribution: record 'failed, then passed on identical code' rather than silently passing (unmeasured)
- notes/items/gh-gotestyourself-gotestsum.md: summaries showed failures while the exit code was 0, and one team said this eroded trust (#423, #281)
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: graceful-fs logs its rename retries only under a debug flag, so a long retry hides each flake; the note says a longer retry must report its count (the case to avoid)

## History
- 2026-11-16 b9: created from the Gradle test-retry plugin
- 2026-11-16 b21: Sources line from ctrf github-test-reporter; statement unchanged
- 2026-11-16 b24: gained a Sources line from Inspect AI
- 2026-11-16 b33: Sources line added from the flaky-detection limits paper
- 2026-11-16 b34: Sources line from the Atlassian flakiness post
- 2026-11-16 b37: Sources line from spec-harness
- 2026-11-16 b41: Sources line from the Travis CI restarted-builds study
- 2026-11-16 f-b37: spec-harness Sources line no longer marked the case to avoid (verifier b37, log 5069): appending every attempt while the gate reads the latest is this technique's own form
- 2026-11-16 b43: Sources line from Omission-Safe Conditional Contracts; statement unchanged
- 2026-11-16 b45: Sources line from the gotestsum study
- 2026-11-16 b46: Sources line from action-junit-report
- 2026-11-16 f-m-b39: line from gh-mictx-spec-harness removed again (verifier m-b39, missed item): f-b37 (log 5069) replaced this line; the code merge left both
- 2026-11-16 f-m-b39: spec-harness and 2003-11772 Sources lines swapped in order, unchanged, so the counted first 6 lines are the same set as before the duplicate removal and the 150-word cap holds
- 2026-11-16 b47: Sources line from the CPython --fail-rerun pull request
- 2026-11-16 b48: Sources line added from Tian Pan's flaky-tests post
- 2026-11-16 f-m-b43: Travis 2003-11772 Sources line restored after the spec-harness line (verifier m-b43, log 6922): there was one copy, so the m-b43 removal deleted the only Travis line
- 2026-11-16 f-b45: gotestsum #423/#281 trust report added (verifier b45, missed, log 6615); preregister-runs-keep-failures has no counted room; statement unchanged
- 2026-11-17 b82: Sources line from the graceful-fs rename polyfill study
