---
name: Drop malformed variants with code before paid evaluation
aliases: [compile check, validity gate]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before scoring a variant, a code check drops it if its output lacks the expected score fields, holds only empty patches, or covers the wrong number of tasks. Broken variants never reach the expensive evaluation.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine is_compiled_self_improve filters children before the benchmark run
- notes/items/arxiv-org-abs-2603-28052.md: Meta-Harness validates the import and smoke-tests each candidate before the full benchmark run
- notes/items/arxiv-org-abs-2610-21244.md: JevHarness rejects a proposal that changes the model or schema version and logs the reason
- notes/items/arxiv-org-abs-2610-22791.md: code gates require all parent methods and 85% of parent lines (one new mechanism, parent verbatim), ban overrides, and require the marker on 3 real tasks
- notes/items/gh-stanford-iris-lab-meta-harness.md: the repo loop import-checks each candidate, smoke-tests it on one task, then benchmarks it
- sources/repos/MSR-Orchard__Self-HPO.md: repo: also bans local-file access; rejections return to the proposer for up to 5 fixes
- sources/repos/jennyzzt__dgm.md: second repo study: each self-modification runs in a fresh container with a 1800 s timeout after replaying its lineage's patches; variants with no non-empty patch or missing results are dropped

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b6: Sources line from Meta-Harness; statement unchanged
- 2026-11-16 b18: Sources line from System1-Arena; statement unchanged
- 2026-11-16 b18: Sources line from Self-HPO; statement unchanged
- 2026-11-16 b32: Sources line added, from the Meta-Harness repo
- 2026-11-17 b98: Sources line from the Self-HPO repo study
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-17 f-b106: continual-harness-evolution Sources line moved to preregister-runs-keep-failures (verifier b106, log 15121): the rule checks a finished evaluation's completeness, not a variant before paid evaluation
- 2026-11-17 b133: Sources line from the DGM repo study; statement unchanged
