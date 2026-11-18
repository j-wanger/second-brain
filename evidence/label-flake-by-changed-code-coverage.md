---
name: Label a failure flaky when the test ran no changed code
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Diff the commit against the last build, probe only changed statements, and label a failing test that executed none of them flaky; only warn when non-code files changed. Use the label as a report, not a gate.

## Sources
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: DeFlaker differential coverage; coverage misses data files, config and reflection, so a real regression can read as flaky
- notes/items/doi-org-10-1145-3180155-3180164.md: the same rule: passed on the previous commit, fails now, and ran none of the changed code; the verdict happens once, in the reporting step
- notes/items/doi-org-10-1145-3180155-3180164.md: limit: both an import graph and runtime coverage miss file reads, so a test the change affected only through a data or text file it reads would be labelled flaky (unmeasured)
- sources/repos/gmu-swe__deflaker.md: repo study; HEAD diffed against its parent; a failing test that ran no changed code is logged FLAKY

## History
- 2026-11-16 b12: created from DeFlaker
- 2026-11-16 b64: Sources line from the DeFlaker study note
- 2026-11-17 f-b64: Sources line: the file-read limit moved here from a bound on retry-only-on-the-cause (verifier b64, log 9931), in general words
- 2026-11-17 b128: Sources line from the DeFlaker repo study
