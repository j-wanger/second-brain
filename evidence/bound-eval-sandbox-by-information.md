---
name: "Bound an eval sandbox by information, not by commands"
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea bound-eval-sandbox-by-information, its lines kept verbatim"
---
Decide what information the question permits and enforce that at one boundary, such as the workspace. An agent searches its whole environment, so a list of denied commands always lags its routes to the answer.

## Sources

- notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md: detect contamination by what the agent could reach, not by scanning the shell commands it typed (unmeasured)
- notes/items/arxiv-org-abs-2610-21244.md: the task adapter owns observations, legal actions and scoring, so the harness cannot read hidden state or change the reward (unmeasured)
- sources/repos/KaituoZhang__AsynCodeBench.md: the hidden final evaluator is deliberately not a stopping oracle during coding, since repeated hidden evaluation would leak evaluation feedback (unmeasured)
- sources/repos/YanShuo1992__PCE.md: the PCE repo maps code hosts and search engines to 127.0.0.1 inside agent containers, and seals package indexes after setup (unmeasured)
- notes/items/arxiv-org-abs-2607-17937.md: keep a read-boundary gate (mounts, manifests, access logs) as a strict-fail condition even when the artifact scores perfectly (inferred from one run)
- notes/items/gh-smol-machines-smolvm.md: networking off by default, egress only to listed hosts, LAN and cloud metadata blocked, so the machine record states what was reachable
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench runs hidden tests from the agent's own workspace with no container, so the agent could read them (the case to avoid, inferred)
- notes/items/gh-anthropics-claude-agent-sdk-python.md: leaving the SDK's setting_sources unset lets user-level memory and rules load into a graded run's context; the note sets it explicitly (inferred default)
- sources/repos/Balanov__uncut.md: README says workspace checks on file tools do not constrain the shell and defers isolation to a disposable container (the case to avoid)
- notes/items/gh-nolabs-ai-nono.md: store the sandbox's resolved capability set and its version in each run's record, a cheap deterministic manifest of what the agent could reach (inferred)
- sources/repos/SprocketLab__librarydesignbench.md: the authored library is mounted read-only, and a healthcheck fails the environment if a comparator production library is importable in any other arm (unmeasured)
- sources/repos/Tencent__SkillHone.md: the docs say limiting a fresh subagent's inherited context does not stop filesystem access to evaluation data, so both backends reject hidden evaluations (unmeasured)
- sources/repos/harbor-framework__terminal-bench-2.md: a verifier deletes inputs the agent could have tampered with, regenerates them, and creates the expected output only after the agent's work has run
- notes/items/gh-tiann-hapi.md: peer tools that let an agent read other sessions' context are a contamination path in graded runs; HAPI ships a kill switch for them (unmeasured)
- sources/repos/c-CRAB-Benchmark__dataset.md: c-CRAB's resolving agent gets each comment's text, file path and diff hunk, and its prompt excludes test code, the merged patch and after-file content (unmeasured)
- sources/repos/SWE-Gym__SWE-Gym.md: SWE-Gym's README warns its task environments hold a git shortcut models can use to reward-hack and tells users to run a git cleanup script first (unmeasured)
- sources/repos/jmueducn__AdverTest.md: AdverTest's generation prompts give the agents only source code, never the bug description, and judge fault detection by running the suite on fixed and buggy versions (unmeasured)
- notes/items/gh-balanov-uncut.md: file tools check paths against the workspace root while the shell is unconfined, so the path check is not isolation (the case to avoid; README: not a sandbox)
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills enforces its verifier's independence by string-matching forbidden paths in its responses inside a shared container, which any unlisted path spelling gets past (the case to avoid, unmeasured)
- notes/items/gh-google-gvisor.md: a user-space kernel narrows kernel-escape risk but not leaks through the mounts and network a container is given, which is the realistic exposure in agent evals (partly inferred)
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: the corrected environment keeps one base commit with no unreachable object and puts tasks on an internal network whose only exit is a package-registry allowlist proxy (unmeasured here)
- sources/repos/anthropics__skills.md: eval-audit.md: an agentic eval prompt gives what a user would report; including the log line, failing test name or file measures reading a hint, not finding one (unmeasured)
- sources/repos/open-compass__AgentCompass.md: network policy is set per phase: harness setup under the baseline policy, the agent run under its own, often stricter policy, and grading under an evaluation policy (unmeasured)
- sources/repos/terzioglub__invoices-api.md: rule adopted after leaks: neither the PR text nor the repo may state the planted problem, so the fake-data generator was removed and PR descriptions made neutral (unmeasured)
- notes/items/arxiv-org-abs-2601-20404.md: a local model wrote each task from the merged PR's diff, which can leak the answer into the prompt; acceptable for a cost study, not for scoring correctness (unmeasured)
- sources/repos/METR__task-standard.md: second study of the standard: the agent gets only the instructions, never get_tasks data, runs as an unprivileged user, and root-owned checkers can be called but not inspected (unmeasured)
- sources/repos/DeepCommit-ai__SWE-Milestone.md: instead of an open registry minus the answer package, the agent gets only its repository's third-party dependency closure locally, with registries cut off, since a name denylist misses sibling packages
- sources/repos/IBM__TDD-Bench-Verified.md: a test-generation benchmark says solutions must predict tests without looking at the fixed code; the rule binds the test generator, which runs outside the harness, so nothing enforces it (unmeasured)
- sources/repos/OpenHands__benchmarks.md: ProgramBench offline isolation rests on the prompt and a cleanroom image, not the sandbox, so its README labels results engineering-grade, with a reserved flag to mark future strict runs (unmeasured)
- sources/repos/perplexityai__SPACE.md: SPACE's slop-score method rests on three isolation rules: implementing agents never see the original diff, reviewers never see which candidate is which, and judge models never see the numbers (unmeasured)
- bound: sources/repos/razzant__ouroboros.md: devtools/benchmarks/gaia/README_harness_compare.md; when the task needs the web, egress is not cut and honesty is checked after the run by an anti-lookup instruction and a rule plus judge trace scan
- notes/items/arxiv-org-abs-2609-06780.md: SWE benchmarks grade only the final patch, so an answer fetched from upstream, git history, caches or memory scores as solved; the study purges future commits and toggles the network (unmeasured)
- notes/items/gh-princeton-pli-hal-harness.md: HAL's Docker runner uses default networking, puts .env secrets in the agent's environment and grades on the host, so it is no contamination boundary (the case to avoid, read from code)
- notes/items/gh-eunomia-bpf-agentsight.md: never mounting hidden grading material, plus allowlisted egress, already proves isolation; tracing access earns its cost only if material must share a filesystem or a real run shows a leak (unmeasured)
- notes/items/gh-superradcompany-microsandbox.md: a placeholder secret sent to a non-allowed host becomes a blocked, logged event, isolation evidence of an exfiltration attempt rather than a scan of shell commands (unmeasured; no structured denial log found)
- notes/items/gh-apple-container.md: with one VM per container that sees only explicit mounts, the run's command line plus inspect output lists everything the agent could read, isolation evidence without scanning shell commands (inferred; network isolation unverified)
- sources/repos/yifanxiong272__harnesstester_artifact.md: a bug-hunting test generator's plan prompt bars issue and PR text, commit messages, diffs and benchmark labels; held by prompt text only, the list-style rule this idea says lags (the case to avoid)
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/swe_bench_pro/METHODOLOGY.md and terminal_bench/README.md; future git history is stripped from task images, and web and browser tools stay off for leaderboard runs, the tool policy, not the network, keeping the solver off the fix (unmeasured)
- notes/items/gh-microsoft-swe-bench-live.md: SWE-bench-Live forbids future commits and fetching the PR, enforced only by human review of submitted trajectories, while reusing an image built at a later commit may carry later git history (inferred; the case to avoid)
- notes/items/gh-mitmproxy-mitmproxy.md: an internal network plus a plain proxy logging host and port gives the same no-other-egress evidence as full interception with less code; add body capture only when host names cannot answer a real question (unmeasured)
- notes/items/epho-io-blog-code-review-agent-in-ci.md: two runs were discarded because the reviewer read planted answers through a repo script and through pull request text; the script stays in git history, so isolation covers history depth and task text, not only mounts (inferred)
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: an eval tool runs each trial in a fresh container, grades in a separate one, stages hidden grader files only after the agent finishes and keeps grader credentials apart; its docs describe no probes of that boundary (unmeasured)
- sources/repos/scaleapi__SWE-Atlas.md: test-writing and refactoring runs reach only an allowlist of package registries and language toolchains plus the agent's API host, and the harness disables one agent's web search and fetch tools, so reference solutions cannot be looked up (unmeasured)
- +11 more like these: notes/items/arxiv-org-abs-2507-02825.md (locked archive; avoid); notes/items/gh-tintinweb-pi-subagents.md (shared host and network; avoid); notes/items/gh-dagger-container-use.md (privileged nesting; avoid); notes/items/gh-harbor-framework-terminal-bench-2.md (grading in agent's container; avoid); notes/items/gh-maximerobeyns-self-improving-coding-agent.md (experiment dir writable; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (file-name leak check; avoid); notes/items/gh-openai-codex.md (keyword denial heuristic); notes/items/gh-langchain-ai-open-swe.md (history ban by prompt only; avoid); notes/items/arxiv-org-abs-2607-24882.md (frozen at pre-fix commit); notes/items/dikrana-dev-blog-agent-memory-revisited.md (sealed git history; second-hand)
## History
- 2026-11-18 c: demoted from idea bound-eval-sandbox-by-information: 'Applied to the eval environment: ... enforce that at one boundary' is how to carry out 'any helper... must see no more than the agent may... Otherwise test information leaks in'; the parent decides what the agent may see.
