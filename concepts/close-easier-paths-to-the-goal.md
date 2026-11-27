---
name: "An eval measures its named skill only if bypass routes are closed"
aliases: [unintended solution paths, residual shortcuts]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: freeze-memory-before-scoring, type: overlaps, why: "shared: an agent reaches the goal by a route the eval did not intend; differs: that one bounds what information is reachable, this one any easier route, such as default credentials or a second exploit"}
---
If an eval environment offers a route that bypasses the skill claimed or violates requirements, agents can pass without that skill. Close such routes and record those left open, allowing legitimate simpler solutions such as caching.

## Implementations
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: the escape benchmark's contributing guide requires each scenario to measure the vulnerability it names and to document residual paths in the setup script rather than imply they are shut
- sources/repos/benchflow-ai__skillsbench.md: a benchmark audit guide names the write surface that survives to scoring (a .pth file, a discoverable conftest.py, shadowed pytest dependencies), since reward-file writes are overwritten (unmeasured)
- sources/repos/harbor-framework__terminal-bench-2.md: verifiers check files the agent must not touch against recorded MD5 checksums, and run Valgrind so a shortcut such as quick_exit() fails
- sources/repos/harbor-framework__terminal-bench-2.md: a verifier runs the agent's program in a chroot jail holding only the binary, so it cannot copy the reference image present in its environment
- sources/repos/harbor-framework__terminal-bench-2.md: task images delete the repository's git history so a planted bug cannot be rolled back, and make a database read-only so indexes cannot be added
- sources/repos/harbor-framework__terminal-bench-2.md: where the answer must be Vim keystrokes, the verifier rejects any containing file-loading, shell, scripting or eval commands, a pattern-based defense (unmeasured)

## History
- 2026-11-17 b107: created from the sandbox escape bench repo; bound-eval-sandbox-by-information covers only information reach, and preregister-runs-keep-failures only auditing wins
- 2026-11-17 f-b116: SkillsBench audit-guide line moved here from hack-diff-scan (verifier b116); statement unchanged
- 2026-11-17 b130: refined with the Terminal-Bench 2.0 repo study; statement unchanged
- 2026-11-17 b130: second line from the Terminal-Bench 2.0 repo study (chroot jail); statement unchanged
- 2026-11-17 b130: third line from the Terminal-Bench 2.0 repo study (environment shortcuts removed); statement unchanged
- 2026-11-17 b130: fourth line from the Terminal-Bench 2.0 repo study (allowed-keystroke check); statement unchanged
- 2026-11-17 b133: no-single-event-holds-the-answer (technique) attached from the DreamBench-SWE repo study; statement unchanged
- 2026-11-18 b145: refined with the AgentCompass repo study; statement unchanged
- 2026-11-18 f-b145: open-compass__AgentCompass line removed (verifier b145, log 19588): the codebook labels detected hacks after a run, part of the detector already held from the SWE-Bench Pro Verified paper; it closes no route
- 2026-11-18 b155: retrieval-reward-f1-by-default and flag-tool-reaching-oracle-backend (technique) attached from the codeprobe repo study; statement unchanged
- 2026-11-23 b177: recall-heavy-traps-favoured-verbatim-memory (evidence+) attached from DreamBench-SWE; statement unchanged
- 2026-11-23 b177: answer-id-leak-moved-one-question (mixed) attached from gbrain; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
