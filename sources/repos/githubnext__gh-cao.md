---
repo: githubnext__gh-cao
url: https://github.com/githubnext/gh-cao
commit: d7df903a9ae07a56e1c2c0c4eb3e507ea991a642
studied: 2026-11-16
files_read: [README.md, docs/agentic-workflow-smells.md, docs/authority-envelopes.md, docs/execution-and-safety.md, docs/activity-cache-compression-analysis.md, dreaming/README.md, optimization/README.md, optimization/operational-value.mjs, optimization-token-optimizer.md, optimization-token-auditor.md, .github/workflows/dreaming-agents-md-curator.md, .github/workflows/shared/authority.mjs, dreaming/.github/graders/dreaming-agents-md-curator-operational-value.sh, research/knowns.md]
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
