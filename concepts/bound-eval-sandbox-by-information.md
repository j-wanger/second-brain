---
name: Bound an eval sandbox by information, not by commands
aliases: [information boundary, deny-list sandbox lags]
kind: principle
parent: freeze-memory-before-scoring
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "one enforced boundary instead of rules the actor can route around"}
---
Applied to the eval environment: decide what information the question permits and enforce that at one boundary, such as the workspace. An agent searches its whole environment, so a list of denied commands always lags its routes to the answer.

## Implementations
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: an eval tool runs each trial in a fresh container, grades in a separate one, stages hidden grader files only after the agent finishes and keeps grader credentials apart; its docs describe no probes of that boundary (unmeasured)
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench runs hidden tests from the agent's own workspace with no container, so the agent could read them (the case to avoid, inferred)
- notes/items/arxiv-org-abs-2609-06780.md: SWE benchmarks grade only the final patch, so an answer fetched from upstream, git history, caches or memory scores as solved; the study purges future commits and toggles the network (unmeasured)
- notes/items/arxiv-org-abs-2610-21244.md: the task adapter owns observations, legal actions and scoring, so the harness cannot read hidden state or change the reward (unmeasured)
- notes/items/gh-balanov-uncut.md: file tools check paths against the workspace root while the shell is unconfined, so the path check is not isolation (the case to avoid; README: not a sandbox)
- +11 more like these: notes/items/arxiv-org-abs-2507-02825.md (locked archive; avoid); notes/items/gh-tintinweb-pi-subagents.md (shared host and network; avoid); notes/items/gh-dagger-container-use.md (privileged nesting; avoid); notes/items/gh-harbor-framework-terminal-bench-2.md (grading in agent's container; avoid); notes/items/gh-maximerobeyns-self-improving-coding-agent.md (experiment dir writable; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (file-name leak check; avoid); notes/items/gh-openai-codex.md (keyword denial heuristic); notes/items/gh-langchain-ai-open-swe.md (history ban by prompt only; avoid); notes/items/arxiv-org-abs-2607-24882.md (frozen at pre-fix commit); notes/items/dikrana-dev-blog-agent-memory-revisited.md (sealed git history; second-hand)
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills enforces its verifier's independence by string-matching forbidden paths in its responses inside a shared container, which any unlisted path spelling gets past (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2607-17937.md: keep a read-boundary gate (mounts, manifests, access logs) as a strict-fail condition even when the artifact scores perfectly (inferred from one run)
- notes/items/gh-apple-container.md: with one VM per container that sees only explicit mounts, the run's command line plus inspect output lists everything the agent could read, isolation evidence without scanning shell commands (inferred; network isolation unverified)
- notes/items/gh-nolabs-ai-nono.md: store the sandbox's resolved capability set and its version in each run's record, a cheap deterministic manifest of what the agent could reach (inferred)
- notes/items/gh-smol-machines-smolvm.md: networking off by default, egress only to listed hosts, LAN and cloud metadata blocked, so the machine record states what was reachable
- notes/items/arxiv-org-abs-2601-20404.md: a local model wrote each task from the merged PR's diff, which can leak the answer into the prompt; acceptable for a cost study, not for scoring correctness (unmeasured)
- notes/items/gh-anthropics-claude-agent-sdk-python.md: leaving the SDK's setting_sources unset lets user-level memory and rules load into a graded run's context; the note sets it explicitly (inferred default)
- notes/items/gh-microsoft-swe-bench-live.md: SWE-bench-Live forbids future commits and fetching the PR, enforced only by human review of submitted trajectories, while reusing an image built at a later commit may carry later git history (inferred; the case to avoid)
- notes/items/gh-princeton-pli-hal-harness.md: HAL's Docker runner uses default networking, puts .env secrets in the agent's environment and grades on the host, so it is no contamination boundary (the case to avoid, read from code)
- notes/items/gh-tiann-hapi.md: peer tools that let an agent read other sessions' context are a contamination path in graded runs; HAPI ships a kill switch for them (unmeasured)
- notes/items/epho-io-blog-code-review-agent-in-ci.md: two runs were discarded because the reviewer read planted answers through a repo script and through pull request text; the script stays in git history, so isolation covers history depth and task text, not only mounts (inferred)
- notes/items/gh-eunomia-bpf-agentsight.md: never mounting hidden grading material, plus allowlisted egress, already proves isolation; tracing access earns its cost only if material must share a filesystem or a real run shows a leak (unmeasured)
- notes/items/gh-google-gvisor.md: a user-space kernel narrows kernel-escape risk but not leaks through the mounts and network a container is given, which is the realistic exposure in agent evals (partly inferred)
- notes/items/gh-mitmproxy-mitmproxy.md: an internal network plus a plain proxy logging host and port gives the same no-other-egress evidence as full interception with less code; add body capture only when host names cannot answer a real question (unmeasured)
- notes/items/gh-superradcompany-microsandbox.md: a placeholder secret sent to a non-allowed host becomes a blocked, logged event, isolation evidence of an exfiltration attempt rather than a scan of shell commands (unmeasured; no structured denial log found)
- notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md: detect contamination by what the agent could reach, not by scanning the shell commands it typed (unmeasured)
- sources/repos/Balanov__uncut.md: README says workspace checks on file tools do not constrain the shell and defers isolation to a disposable container (the case to avoid)
- sources/repos/DeepCommit-ai__SWE-Milestone.md: instead of an open registry minus the answer package, the agent gets only its repository's third-party dependency closure locally, with registries cut off, since a name denylist misses sibling packages
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: the corrected environment keeps one base commit with no unreachable object and puts tasks on an internal network whose only exit is a package-registry allowlist proxy (unmeasured here)
- sources/repos/KaituoZhang__AsynCodeBench.md: the hidden final evaluator is deliberately not a stopping oracle during coding, since repeated hidden evaluation would leak evaluation feedback (unmeasured)
- sources/repos/METR__task-standard.md: second study of the standard: the agent gets only the instructions, never get_tasks data, runs as an unprivileged user, and root-owned checkers can be called but not inspected (unmeasured)

- sources/repos/IBM__TDD-Bench-Verified.md: a test-generation benchmark says solutions must predict tests without looking at the fixed code; the rule binds the test generator, which runs outside the harness, so nothing enforces it (unmeasured)
- sources/repos/OpenHands__benchmarks.md: ProgramBench offline isolation rests on the prompt and a cleanroom image, not the sandbox, so its README labels results engineering-grade, with a reserved flag to mark future strict runs (unmeasured)
- sources/repos/SWE-Gym__SWE-Gym.md: SWE-Gym's README warns its task environments hold a git shortcut models can use to reward-hack and tells users to run a git cleanup script first (unmeasured)

- sources/repos/SprocketLab__librarydesignbench.md: the authored library is mounted read-only, and a healthcheck fails the environment if a comparator production library is importable in any other arm (unmeasured)
- sources/repos/Tencent__SkillHone.md: the docs say limiting a fresh subagent's inherited context does not stop filesystem access to evaluation data, so both backends reject hidden evaluations (unmeasured)
- sources/repos/YanShuo1992__PCE.md: the PCE repo deletes eval scripts that embed the gold test patch, maps code hosts and search engines to 127.0.0.1 inside agent containers, and seals package indexes after setup (unmeasured)

## History
- 2026-11-16 b10: created from the eval-sandbox post as a child of freeze-memory-before-scoring; adds the environment, not only memory or helpers, as a leak path, and the information boundary as the control
- 2026-11-16 b13: refined with SpecBench; statement unchanged
- 2026-11-16 b14: hidden-tests-symlinked-back (evidence+) attached from R2E-Gym; statement unchanged
- 2026-11-16 b15: refined with tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b15: denied-reads-flag-contamination (technique) attached from Anthropic's sandboxing post; statement unchanged
- 2026-11-16 b16: logs-showed-shortcuts-scores-hid (evidence+) attached from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b18: refined with Shortcutting the Fix; statement unchanged
- 2026-11-16 b18: network-off-agents-switched-channel (evidence+) and classify-leaks-by-channel (technique) attached from Shortcutting the Fix; statement unchanged
- 2026-11-16 b18: leak-inflation-model-specific and isolation-closed-answer-access (evidence+), rebuild-repo-as-one-commit and allowlist-task-metadata (technique) attached from SWE-Bench Pro Verified; statement unchanged
- 2026-11-16 b18: integrity-verdict-beside-outcome (technique) and exploits-start-mid-run (evidence+) attached from BenchShield; statement unchanged
- 2026-11-16 b18: web-access-fetched-fix (evidence+) attached from What Does a Harness Buy?; statement unchanged
- 2026-11-16 b18: refined with System1-Arena; statement unchanged
- 2026-11-16 b20: egress-log-as-isolation-evidence (technique) attached from antfu/dev-container; statement unchanged
- 2026-11-16 b20: Sources line on denied-reads-flag-contamination from sandbox-runtime; statement unchanged
- 2026-11-16 b20: refined with UNCUT; statement unchanged
- 2026-11-16 b21: private-config-for-agent-cli (technique) attached from LiteLLM; statement unchanged
- 2026-11-16 b21: refined with container-use; statement unchanged
- 2026-11-16 b21: refined with Terminal-Bench 2.0 (counted line); statement unchanged
- 2026-11-16 b22: refined with SICA (counted line); statement unchanged
- 2026-11-16 b22: refined with the METR Task Standard (counted line); SICA gloss shortened for room; statement unchanged
- 2026-11-16 b22: refined with the Codex sandbox crates (counted line); statement unchanged
- 2026-11-16 b23: seed-workspace-from-committed-head (technique) attached from pipod; statement unchanged
- 2026-11-16 b23: git-history-leaked-task-fixes and trajectory-scans-missed-cheating (evidence+) attached from SWE-bench issue 465; statement unchanged
- 2026-11-16 f-b22: lgtm-agent-eval-harness counted-line entry added, marked avoid, moved from freeze-memory-before-scoring (verifier b22, log 2770); statement unchanged
- 2026-11-16 f-b22: Codex denial-heuristic entry removed and kept as a limit in the Sources line of denied-reads-flag-contamination (verifier b22, log 2801); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b24: git-log-found-future-fix (evidence+) attached from SWE-Gym; statement unchanged
- 2026-11-16 b24: repair-in-detached-clone (technique) attached from SkillHone; statement unchanged
- 2026-11-16 b24: split-task-payload-by-side (technique) attached from SWEeper-Bench; statement unchanged
- 2026-11-16 b25: isolation-rerun-diff (technique) attached and Sources lines on rebuild-repo-as-one-commit and leak-inflation-model-specific, from OpenAI's SWE-bench Pro audit note; statement unchanged
- 2026-11-16 b25: strip-comments-from-planted-bugs (technique) attached from ACH; statement unchanged
- 2026-11-16 b26: refined with the ABC checklist paper; statement unchanged; locked-test-archive-overwritten (evidence+) attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 8 lines counted; glosses shortened, no source dropped
- 2026-11-16 b28: refined with Open SWE (counted line); statement unchanged
- 2026-11-16 b30: fatal-and-advisory-leak-scan (technique) attached from Agent Retrieval Bench; statement unchanged
- 2026-11-16 b30: egress-locked-no-push-pod (technique) attached from the two-agent context-file ablation; statement unchanged
- 2026-11-16 f-b26: verifier b26 (log 3266): records that b26 reworded the tintinweb/pi-subagents counted-line gloss (wording only); statement unchanged
- 2026-11-16 f-b28: open-swe counted entry marked the case to avoid and stray ')' removed (verifier b28, log 3588): its eval history ban is held by prompt only; statement unchanged
- 2026-11-16 f-b28: three counted-entry glosses shortened for room (wording only); statement unchanged
- 2026-11-16 f-b30: arxiv-org-abs-2607-24882 counted entry added, moved from split-task-payload-by-side (verifier b30, log 3846); SpecBench line shortened for room (wording only); statement unchanged
- 2026-11-16 b35: refined with Agent Memory, Revisited (counted line); one gloss shortened for room; statement unchanged
- 2026-11-16 b38: shell-grammar-guard-arms-race (evidence+) attached from Andon; statement unchanged
- 2026-11-16 b43: evidence attached from Lessons Outlive Their Failures; statement unchanged
- 2026-11-16 b51: carry-only-workspace-between-checkpoints (technique) attached from SlopCodeBench; statement unchanged
- 2026-11-16 b51: refined with CoEvoSkills; statement unchanged
- 2026-11-16 b59: refined with the context-rot white-box study; statement unchanged
- 2026-11-16 b63: refined with apple/container; statement unchanged
- 2026-11-16 b63: shadow-mount-hides-paths and file-open-log-as-isolation-evidence (technique) attached from Gondolin; statement unchanged
- 2026-11-16 b63: refined with nono; statement unchanged
- 2026-11-16 b63: refined with smolvm; statement unchanged
- 2026-11-16 b63: agents-read-other-sessions-in-eval (evidence+) attached from CABRA; statement unchanged
- 2026-11-16 b63: benchmark-harness-leaks-found (evidence+) attached from Sourcegraph's large-codebase post; statement unchanged
- 2026-11-16 b67: refined with the AGENTS.md efficiency paper; statement unchanged
- 2026-11-16 b67: refined with the Claude Agent SDK for Python; statement unchanged
- 2026-11-17 b68: refined with SWE-bench-Live; statement unchanged
- 2026-11-16 b69: refined with the HAL harness repo; statement unchanged
- 2026-11-17 b69: refined with HAPI; statement unchanged
- 2026-11-17 b72: refined with the epho CI review post; statement unchanged
- 2026-11-17 b74: agent-visibility-declared-in-files (technique) attached from debug-gym; statement unchanged
- 2026-11-17 b77: refined with AgentSight; statement unchanged
- 2026-11-17 b77: refined with gVisor; statement unchanged
- 2026-11-17 b77: refined with mitmproxy; statement unchanged
- 2026-11-17 b78: refined with microsandbox; statement unchanged
- 2026-11-17 b78: refined with Willison's sandbox field guide post; statement unchanged
- 2026-11-17 b89: Implementations line from the uncut repo note
- 2026-11-17 b91: Implementations line from SWE-Milestone
- 2026-11-17 f-b89: verifier b89 (log 13283): uncut line moved to fixed-boundary-over-approvals; uncut is a coding harness, not an eval, and this idea is stated for the eval environment; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the TDD-Bench-Verified repo study
- 2026-11-17 b97: leak-attempt-tiers-from-commands (technique) attached from ReasoningEffortLLM; statement unchanged
- 2026-11-17 b97: refined with ReasoningEffortLLM; statement unchanged
- 2026-11-17 b97: refined with AsynCodeBench; statement unchanged
- 2026-11-17 b97: prereg-then-scan-variant-workspaces (technique) attached from open-agent-harness; statement unchanged
- 2026-11-17 b98: refined with a second METR task-standard study; statement unchanged
- 2026-11-17 b98: refined with the ExecCritic repo study; statement unchanged
- 2026-11-17 b100: refined with the OpenHands benchmarks repo study; statement unchanged
- 2026-11-17 f-b98: ExecCritic line removed (verifier b98, log 14270): the prune-and-check step is the stored technique scrub-history-abort-if-dirty, where it is now a Sources line; statement unchanged
- 2026-11-17 b104: refined with the SWE-Gym repo study; statement unchanged
- 2026-11-17 b105: refined with the LibraryDesignBench repo study; statement unchanged
- 2026-11-17 b106: refined with the SkillHone repo study; statement unchanged
- 2026-11-17 b108: Implementations line from the PCE repo
