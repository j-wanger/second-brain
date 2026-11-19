---
name: Assemble a one-shot generation prompt part by part
aliases: [one-shot prompt assembly, single-call context]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: keep-loaded-context-small, type: contrasts, why: "that one governs context loaded every turn; this one a prompt assembled once for a single generation call"}
---
For a single generation call, build the prompt from separate parts, such as the code being written, what it depends on and retrieved snippets, and decide each part's content and budget on its own.

## Implementations
- sources/repos/commit-0__commit0.md: the first message is built from labelled sections (task, reference spec, repository information, unit tests), each truncated to its own character budget, default 10000 (unmeasured)
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: each test-generation or repair prompt holds the focal context picked by dependency analysis and the test; error lines are added only while they fit what remains under a cap of 2/3 of the model context (unmeasured)
- sources/repos/giampaolo__psutil.md: only the top in-development changelog block is sent, the diff is cut at 20_000 characters and issue bodies at 6000 (unmeasured)

## History
- 2026-11-17 f-fix-b111: created (verifier fix-b111, logs 16185 and 16186): two fixes logged a store_gap that no idea covers one-shot prompt assembly, which PROCESS makes new; focal-context-by-dependency-analysis restored and truncate-each-prompt-part-from-its-far-end moved here
- 2026-11-17 f-fix-b115: chatunitest line restated to match the code: error lines fill only what the context and test leave under the cap (verifier fix-b115, log 16635); statement unchanged
- 2026-11-17 b120: refined with the Commit0 repo study; signature-stubs-as-code-context (technique) attached; statement unchanged
- 2026-11-17 b120: greedy-snippet-fill-by-source-priority (technique) attached from the Continue repo study; statement unchanged
- 2026-11-17 m-b119: merge repair: the union merge kept the pre-f-fix-b115 chatunitest line and split History with the restated line inside it; old line removed, restated line moved under Implementations, History blocks joined; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the psutil repo study; statement unchanged
- 2026-11-17 b133: pr-context-smallest-files-first (technique) attached from the code-review-benchmarks repo study; statement unchanged
- 2026-11-18 f-b140: section-aware-example-truncation (technique) attached, moved from keep-loaded-context-small (verifier b140, log 19141); statement unchanged
