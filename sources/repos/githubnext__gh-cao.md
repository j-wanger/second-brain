---
repo: githubnext__gh-cao
url: https://github.com/githubnext/gh-cao
commit: d7df903a9ae07a56e1c2c0c4eb3e507ea991a642
studied: 2026-11-16
files_read: [README.md, docs/agentic-workflow-smells.md, docs/authority-envelopes.md, docs/execution-and-safety.md, docs/activity-cache-compression-analysis.md, dreaming/README.md, optimization/README.md, optimization/operational-value.mjs, optimization-token-optimizer.md, optimization-token-auditor.md, .github/workflows/dreaming-agents-md-curator.md, .github/workflows/shared/authority.mjs, dreaming/.github/graders/dreaming-agents-md-curator-operational-value.sh, research/knowns.md, docs/agent-analysis.md, docs/operation-patterns.md, docs/operational-value.md, docs/admission-gate.md, adr/work-claim.md, specs/state-mediated-coordination.md, research/action-center.md, docs/computation-intelligence.md, docs/intelligence.md, activity/computations/intelligence.mjs, activity/token-intervention-lifecycle.mjs, activity/problem-clustering.mjs, activity/repository-memory.mjs, activity/mcp-server.mjs, .github/workflows/cao-evolution-efficiency.md, .github/workflows/cao-evolution-failures-investigator.md, .github/workflows/design-decision-gate.md, .github/workflows/shared/review-bundle.md, .github/workflows/shared/policy.mjs, .github/workflows/shared/control.mjs, .experimental/optimization/collect-token-efficiency.sh, .experimental/optimization/.github/graders/optimization-token-optimizer-operational-value.sh, AGENTS.md, cao-evolution/README.md, skills/debug-cao/references/failure-routes.md, docs/rollout-and-routing.md]
deepened: 2026-11-16
---
Central Agentic Ops (CAO) is a GitHub Next research prototype that runs fleets of GitHub Agentic Workflows from a control repository: orchestrators pick targets and dispatch bounded workers under checked-in policy, writes go only through declared safe outputs, and a dashboard collects run cost, smells and graded outcomes.

## Items

### 1. technique: Deterministic pre-fetch before the agent runs: a script gathers capped evidence (30 PRs, 60 review comments, 400 chars each, 90-day window) into one JSON file, and the prompt tells the agent to treat it as authoritative, not re-read it, and emit noop if unsupported.
file: `.github/workflows/dreaming-agents-md-curator.md`
>         const CHURN_WINDOW_DAYS = 90;
>         const PR_LOOKBACK_DAYS = 90;
>         const MAX_PULL_REQUESTS = 30;
>         const MAX_REVIEW_COMMENTS = 60;
>         const MAX_COMMENT_CHARS = 400;
file: `.github/workflows/dreaming-agents-md-curator.md`
> Use the precomputed evidence as authoritative. Do not pretty-print or reread the entire prefetch file, repeat the same target-file reads, or broaden the investigation after the evidence supports a bounded change set. Use short, targeted git/grep/sed/wc checks only to verify proposed edits; do not use Python, Node, sh, broad recursive searches, or exploratory arithmetic. After the scope and gain gates pass, make one bounded open-issue lookup and publish the issue immediately. If the evidence does not support an issue, emit noop rather than continuing to investigate.

### 2. technique: AGENTS.md health audit computed in code: token estimate as bytes/4, backticked paths checked for existence, package-manager conflicts across instruction files and lockfiles, and an in-flight PR check that blocks competing proposals.
file: `.github/workflows/dreaming-agents-md-curator.md`
>             estimated_tokens: Math.round(Buffer.byteLength(agentsMarkdown, 'utf8') / 4),
file: `.github/workflows/dreaming-agents-md-curator.md`
>         // Campaign-manager and command conflicts across instruction files are a top failure class:
>         // an agent that reads two files with contradicting commands picks one at random.
file: `.github/workflows/dreaming-agents-md-curator.md`
>         // Loop prevention: an open pull request already editing an instruction file means the
>         // previous proposal is still in flight, so a new proposal would race it.
file: `.github/workflows/dreaming-agents-md-curator.md`
> | Size | `agents_md.lines`, `agents_md.bytes`, `agents_md.estimated_tokens` | under 200 lines and under 10 KB; every run pays this cost |

### 3. idea: Repeated human review corrections on agent-authored PRs are the strongest signal of a missing or ignored rule in ambient instructions; mine them to curate AGENTS.md.
file: `.github/workflows/dreaming-agents-md-curator.md`
>         // Pull request evidence: repeated human corrections are the strongest signal of a missing rule.
file: `.github/workflows/dreaming-agents-md-curator.md`
> Weigh review comments on agent-authored pull requests (`pull_author_type: bot`) highest: a correction repeated on two or more pull requests is direct evidence of a missing or ignored rule.

### 4. technique: Authority can only narrow across handoffs: a pure kernel takes the lesser of requested and policy mode, rejects caps above policy, and rejects any child envelope that widens a parent grant; delegation must be false.
file: `.github/workflows/shared/authority.mjs`
>   if (value > limit) throw new AuthorityError(`${name} exceeds checked-in policy`);
file: `.github/workflows/shared/authority.mjs`
>     if (!ceiling || lesserMode(grant.mode, ceiling.mode) !== grant.mode
>       || ceiling.destination.toLowerCase() !== grant.destination.toLowerCase()) {
>       throw new AuthorityError("handoff widens a scoped grant");
file: `.github/workflows/shared/authority.mjs`
>   if (envelope.delegation !== false) throw new AuthorityError("direct operation delegation is not supported");
file: `docs/authority-envelopes.md`
> The kernel is `.github/workflows/shared/authority.mjs`. Its resolution and
> validation functions have no GitHub, filesystem, credential or dispatch access.

### 5. technique: Outcome grader that separates no-op from failure: a jq script scores 1 only for one target-bound issue containing five required sections, 0 for malformed or off-target output, and null when the run no-ops or the target is unknown.
file: `dreaming/.github/graders/dreaming-agents-md-curator-operational-value.sh`
> # Measures whether the current run requested a target-bound, evidence-complete
> # AGENTS.md optimization issue. Ratio, higher is better: 1 conforming, 0
> # contradictory, null when the assignment is unavailable or the run no-ops.
file: `dreaming/README.md`
> The evaluator grades validated requests available in the current run. It does not treat a requested issue as applied, accepted, or merged. Missing target evidence and explicit no-op outcomes remain `null`; malformed, inconsistent, or off-target requests score `0`.

### 6. instance: Orchestrator/worker split with fail-closed scope: only orchestrators discover and dispatch; each worker gets one target, read-only tools and declared safe outputs, and missing facts stop or shrink the run, never widen it (unmeasured).
file: `docs/execution-and-safety.md`
> | worker workflow | Repository analysis, declared safe outputs, permissions, and execution limits | Repository discovery, downstream dispatch, or mode escalation |
file: `docs/execution-and-safety.md`
> fail, skip, or report incomplete -- never infer broader authority

### 7. idea: Design smells of agentic workflows: requiring an answer without allowing missing-data/noop creates hallucination pressure, and success judged by the agent's own claim rather than repository state or tests is not evidence.
file: `docs/agentic-workflow-smells.md`
> - **Hallucination pressure:** The instructions require an answer even when tools
>   or evidence are unavailable instead of permitting `missing-tool`,
>   `missing-data`, or `noop`.
> - **Self-certified success:** Completion depends on the agent's claim rather than
>   repository state, tests, or another independently observable outcome.
file: `docs/agentic-workflow-smells.md`
> | Agentic overkill | Deterministic automation would be simpler and more predictable | Replace the agentic step with a script, action, or query |

### 8. instance: Offloading prompt sections to smaller-model inline sub-agents is scored on independence (3), small-model adequacy (3), parallelism (2) and size (2); 6+ is a strong candidate, at most 3 sub-agents (unmeasured).
file: `optimization-token-optimizer.md`
> | Independence | Can the section run without outputs from other sections? | 3 |
> | Small-model adequacy | Is the work mostly extractive, classificatory, or formatting? | 3 |
> | Parallelism | Could it run concurrently with other sections? | 2 |
> | Size | Is the task substantial enough to justify an agent call? | 2 |
file: `optimization-token-optimizer.md`
> - `6+`: strong candidate
file: `optimization-token-optimizer.md`
> Recommend at most 3 inline sub-agents, and only when the combined opportunity is clearly material. Keep any proposed agent prompt concise and imperative.

### 9. finding: Registered tool schemas cost context even with no call: a GitHub MCP server with about 40 tools adds 10-15 KB of schema per turn, and pruning cut context by 8-12 KB per call in smoke workflows.
file: `research/knowns.md`
> - Tool registrations can add schema context to every model request even when no call occurs. A GitHub MCP server with about 40 tools can add 10-15 KB of schema per turn; measured pruning reduced context by 8-12 KB per call in smoke workflows.
limits: stated in a research synthesis ("not an implemented dashboard"); only "smoke workflows", no run count, model or source run cited.

### 10. idea: Judge an agentic workflow by the repository outcome it attains across eligible opportunities, not by runs, generated output or the agent's own assessment; a person reaching the same outcome counts as success, and a missing assessment is not zero.
file: `docs/operational-value.md`
> It measures repository outcomes rather than workflow runs, generated output, or an agent's assessment. A person or another system achieving the same outcome must count as success under the same contract.
file: `docs/operational-value.md`
> A published packet is not a collector registration, a collection decision is
> not an outcome, and a missing assessment is not zero.

### 11. technique: Read-only evidence MCP for agents exposes exactly two tools (catalog, then named query) so the tool list stays constant however many queries exist; every result carries availability metadata separating empty from unavailable.
file: `docs/agent-analysis.md`
> The Node snapshot MCP server exposes exactly these two tools, in that order, so the tool
> catalog stays constant no matter how many dashboard queries exist. It does not
> expose raw SQL and does not accept arbitrary query definitions.
file: `docs/agent-analysis.md`
> - `available`: the query ran and returned rows.
> - `empty`: the query ran against present evidence and matched no rows.
> - `unavailable`: the query could not run, for example because it needs a source
>   the downloaded snapshot does not contain. `query-diagnostic` explains why.
file: `activity/mcp-server.mjs`
>     const payload = name === 'cao_catalog'

### 12. idea: Coordinate many agents through committed state, not conversation: repeated per-campaign discovery costs O(CR) and agent-to-agent messaging O(A^2); aim for O(ΔE + W), invoke an agent only when changed evidence needs judgment, and pass references instead of payloads.
file: `specs/state-mediated-coordination.md`
> CAO coordinates many campaigns across many repositories. Repeating discovery
> and ranking in each campaign approaches $O(CR)$ work for $C$ campaigns and $R$
> repositories. Direct communication among $A$ agents may approach $O(A^2)$
> messages. Both forms repeat context acquisition and consume agent capacity
> without necessarily producing additional repository outcomes.
file: `specs/state-mediated-coordination.md`
> This specification defines a target in which coordination cost approaches
> $O(\Delta E + W)$, where $\Delta E$ is changed evidence and $W$ is admitted
> work.
file: `specs/state-mediated-coordination.md`
> - use agent conversation as a lock, lease, queue, or retry mechanism;
> - require agents to poll one another for completion;
> - copy large artifacts into multiple handoff messages when a stable reference
>   is available; or
> - infer completion from silence or elapsed time.

### 13. instance: Proposed Work/Claim ledger between orchestrator decision and worker run: Work is immutable durable intent, each Claim binds it to one worker at an exact git SHA, and retries create new Claims instead of mutating old ones (unmeasured).
file: `adr/work-claim.md`
> A **Claim** represents assignment of one Work item to one immutable worker revision:
file: `adr/work-claim.md`
> Claims are immutable.
> 
> Retries create new Claims rather than mutating old Claims.
file: `adr/work-claim.md`
> - **Status:** Proposed

### 14. technique: Operator feedback on an advisory decision applies only while the decision's input fingerprint is unchanged; feedback recorded against an older fingerprint is reported stale and cannot suppress changed evidence. A group with at least 3 observed failures becomes act-now.
file: `activity/computations/intelligence.mjs`
> const DEFAULT_ACT_NOW_FAILURE_COUNT = 3;
file: `activity/computations/intelligence.mjs`
>     const matchingFeedback = decisionFeedback.filter((record) => (
>       record.inputFingerprint === inputFingerprint
>     ));
>     for (const record of decisionFeedback) {
>       if (record.inputFingerprint !== inputFingerprint) staleFeedbackIds.add(record.feedbackId);
>     }
file: `docs/computation-intelligence.md`
> Feedback for the same Decision ID but an older input fingerprint is reported as
> stale and cannot suppress changed evidence.

### 15. technique: A pre-agent script decides whether the agent has work at all (ADR required only above 100 core-line additions or with a label; diff withheld above 300 files); the drafting sub-agent must return insufficient_evidence rather than invent rationale.
file: `.github/workflows/design-decision-gate.md`
>       if [ "$FILE_COUNT" -le 300 ]; then
file: `.github/workflows/design-decision-gate.md`
>           requires_adr: ($implementation or $additions > 100)
file: `.github/workflows/design-decision-gate.md`
> 2. If `requires_adr` is false, call `noop` with the measured core additions and stop.
file: `.github/workflows/design-decision-gate.md`
>   - insufficient evidence: `{"status":"insufficient_evidence","missing":["..."]}`.

### 16. technique: Failure-triage prefetch computes what the agent may conclude: a failure with zero jobs and no logs gets constraints forbidding root-cause inference, P0/P1 severity and fix issues; log windows lacking a fault marker are flagged as likely missing the fault.
file: `.github/workflows/cao-evolution-failures-investigator.md`
>           const evidenceFree = jobCount === 0 && retrievableLogCount === 0;
file: `.github/workflows/cao-evolution-failures-investigator.md`
>             classification_constraints: {
>               may_infer_root_cause: !evidenceFree,
>               may_classify_p0_or_p1: !evidenceFree,
>               may_create_focused_fix_issue: !evidenceFree,
>               later_success_negates_current_high_priority: evidenceFree && laterSuccess,
>             },
file: `.github/workflows/cao-evolution-failures-investigator.md`
>               capture_likely_missed_fault: !hasFaultMarker,
file: `.github/workflows/cao-evolution-failures-investigator.md`
> Do not invent a root cause. When the evidence only supports an observation, say so and mark the bucket as needing more evidence.

### 17. technique: Graduated fleet rollout with safe defaults: mode defaults to review (writes go to a private review repo), max-repositories to 1, and the admitted count is the smallest of the cap and the rounded-up rollout percentage.
file: `.github/workflows/shared/policy.mjs`
>     mode: "review",
>     "max-repositories": 1,
>     "rollout-percent": 100,
file: `.github/workflows/shared/control.mjs`
>     ? 0 : Math.max(1, Math.ceil(candidates.length * context.policy.rollout_percent / 100));
>   const maximum = Math.min(context.policy.max_repositories, percentCap);
file: `docs/rollout-and-routing.md`
> Absolute caps default to `1`, so missing configuration cannot create broad fan-out.

### 18. instance: Proposed promotion gate for cheaper workflow variants is a non-inferiority test: promote only if the lower confidence bound of cost saving exceeds a minimum and of quality difference exceeds a negative margin; inconclusive is not non-inferior (unmeasured).
file: `research/action-center.md`
> | **M11 Optimization gate** A13 | X JOIN full-path cost/frozen quality; require `LCB(costControl-costVariant)>minSaving` and higher-is-better `LCB(qualityVariant-qualityControl)>-margin`. | Reviewed promotion after safety/coverage/maturity/valid uncertainty gates. U/P design/costs; inconclusive is not non-inferior. |

### 19. instance: The portfolio-efficiency agent may file an issue only for a recommendation with a conservative expected improvement of at least 10 percent in one measured dimension and a named verification metric; otherwise noop, with no routine status reports (unmeasured).
file: `.github/workflows/cao-evolution-efficiency.md`
> Create one issue only when a recommendation is supported by complete measurements, has a conservative expected improvement of at least 10 percent in one measured cost, latency, failure, or review-health dimension, preserves required coverage and safety, and names a verification metric. If a matching issue exists, comment only when the selected campaign, measurements, priority, or recommended action materially changed. Otherwise call `noop`; do not publish a routine weekly report, speculative optimization, duplicate recommendation, or healthy-status update.

### 20. finding: Secondhand research note: MemLineage's signed memory ancestry showed zero attack success only on a finite harness with six banking pairs; parent omission, diluted edges and longer laundering chains can fail open
file: `adr/research/campaign-knowledge-service.md`
> | MemLineage | Signed ancestry, conditional trust propagation, sensitive-action gate [82](https://arxiv.org/html/2605.14421v1) | Prevent memory from laundering authority; signatures prove origin/integrity, not truth |
file: `adr/research/campaign-knowledge-service.md`
> MemLineage's zero-ASR finite harness and six banking pairs are conditional evidence. Parent omission, diluted edges and longer laundering chains can fail open; trusted inference is assumed, multi-host replication untested, attention attribution deferred, and stricter defaults trade utility for protection. Record permissible input identifiers/versions at the service boundary; require independent current authority for actions.
limits: Secondhand reading of one paper in a design-research note; finite harness, six scenario pairs, trusted inference assumed, multi-host replication untested.
decision: agent-memory/3 (condition): Provenance tags propagated through derived entries can fail open; the note pairs them with independent current authority for actions rather than trusting lineage alone.

### 21. instance: A Git-backed shared memory design notes that anyone with read access to the backing repository can read other paths and history: folders, sparse checkout and orphan branches are not access control (unmeasured)
file: `adr/research/campaign-knowledge-service.md`
> A principal with backing-repository read access can obtain other paths/history: folders, sparse checkout and orphan branches are not ACLs. Align disclosure groups or use an explicitly trusted service; do not give agents broad tokens. Target-local refs remain an explicitly authorized topology, not control-policy authority. [96](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-teams-and-people-with-access-to-your-repository)
decision: agent-memory/3 (condition): Plain files in one repo set the sharing scope to the repo's readers; when memory scopes differ by person, the file store must split along disclosure groups or sit behind a service.
