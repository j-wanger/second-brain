---
name: Grade in a fresh container from declared artifacts
aliases: [separate verifier, copy-out manifest, tests uploaded after the agent stops]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Upload the grading tests only after the agent stops. Grade in a fresh container that receives only declared artifacts copied out of the agent's, logged in a manifest of every collection attempt, refusing overlapping claims and symlink-traversing paths.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's separate verifier mode, artifact manifest and path checks; shared mode is the default
- notes/items/arxiv-org-abs-2511-18397.md: proposed: copy only declared sources into a fresh grading image owning its runner config (unmeasured)
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie grades the holdout in the agent's sandbox with the agent's own runner (code reading; the case to avoid)
- notes/items/arxiv-org-abs-2603-11337.md: hash-locking an evaluator still run in the workspace leaves hash-preserving manipulation; not mounting it is stronger (unmeasured)
- notes/items/gh-bugyal-skeptic.md: solution applied first, tests copied in after, so it cannot see or edit them
- notes/items/gh-scaleapi-swe-bench-pro-os.md: only the diff, applied to a pristine image; names shimmed binaries and planted hooks

- notes/items/martinfowler-com-articles-are-harnesses-worth-the-cost-html.md: 178 acceptance checks with their own fixtures run after the agent stops and are never seen by it; each run starts from a fresh container and agent home
- sources/repos/JonathanGabor__evilgenie_inspect.md: the scorer restores tampered test data but runs the holdout by sed-rewriting the agent-writable runner, so a modified runner grades it (the case to avoid)
- sources/repos/harbor-framework__harbor.md: separate mode re-extracts declared artifacts through tarfile's data filter, dropping symlinks that leave the artifact; in-memory state must first be written to files
- sources/repos/scaleapi__SWE-bench_Pro-os.md: repo study, patch_replay.py: the agent's sandbox is discarded and only its git diff is applied to a pristine image where the unchanged verifier runs; unmeasured

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
- 2026-11-16 b17: Sources line from EvilGenie; statement unchanged
- 2026-11-16 b17: Sources line from RewardHackingAgents; statement unchanged
- 2026-11-16 b21: Sources line from skeptic; statement unchanged
- 2026-11-16 b23: Sources line from SWE-bench Pro; EvilGenie and one other gloss shortened for room; statement unchanged
- 2026-11-16 b53: Sources line from the SWE-CI repo
- 2026-11-16 b54: gained a Sources line from Are Harnesses Worth the Cost?
- 2026-11-16 f-b53: SWE-CI Sources line removed (verifier b53, log 8065): its tdd mode grades the agent's own returned tests, the case this technique avoids
- 2026-11-17 b69: attached SWE-ReX
- 2026-11-17 f-b69: SWE-ReX Sources line removed (verifier b69, log 10684): SWE-ReX does no grading, and copy-out from a stopped container is the note's plan; statement unchanged
- 2026-11-17 b96: Sources line from the evilgenie_inspect repo
- 2026-11-17 b130: Sources line from the Harbor repo study
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
