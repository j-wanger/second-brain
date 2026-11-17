---
repo: automazeio__ccpm
url: https://github.com/automazeio/ccpm
commit: 3294c85b92b7846c1aec328ef40068022c841c5e
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, skill/ccpm/SKILL.md, skill/ccpm/references/execute.md, skill/ccpm/references/conventions.md, skill/ccpm/references/structure.md, skill/ccpm/references/scripts/next.sh]
---
CCPM is an Agent Skill for spec-driven delivery: PRD to epic to task files to GitHub issues, then parallel sub-agents per work stream, with project state held in markdown files under `.claude/` and read-only reporting done by bash scripts.

## Items

### 1. technique: Script-first rule: deterministic read-and-report operations (status, standup, next, blocked, search, validate) are routed to bash scripts instead of the LLM; the model is reserved for work that needs reasoning.
file: `skill/ccpm/SKILL.md`
> For deterministic operations — anything that reads and reports without needing reasoning — always run the bash script directly rather than doing the work manually:
file: `skill/ccpm/SKILL.md`
> Use the LLM for work that requires reasoning: writing PRDs, analyzing parallelism, launching agents, synthesizing updates.
file: `README.md`
> **🤖 Deterministic ops run as scripts** — status, standup, search, validate all run as bash scripts: fast, consistent, no LLM token cost.

### 2. finding: Skill-vs-no-skill eval: PRD creation 4/4 vs 2/4, issue execution 4/4 vs 0/4, standup 3/3 vs 1/3; overall 100% vs 27.7%.
file: `README.md`
> | PRD creation (brainstorm-first, correct paths) | ✅ 4/4 | ❌ 2/4 |
> | Issue execution (analysis + worktree checks) | ✅ 4/4 | ❌ 0/4 |
> | Standup (runs script, real data) | ✅ 3/3 | ❌ 1/3 |
> | **Overall** | **100%** | **27.7%** |
limits: none stated; 11 checks total across 3 scenarios, model, harness and trials not given, and the criteria score adherence to the skill's own conventions (paths, script use), so the baseline is graded on rules it was never told. The "89% less time" etc. figures above it are unsourced team reports.

### 3. instance: Sub-agent prompt scopes each parallel stream to an explicit file list; going out of scope means note it in a progress file and wait, conflicts are never auto-resolved, progress is reported through files and commits (unmeasured).
file: `skill/ccpm/references/execute.md`
>     3. Work ONLY in your assigned files
>     4. Commit frequently: "Issue #<N>: <specific change>"
>     5. Update progress in: .claude/epics/<epic>/updates/<N>/stream-<X>.md
>     6. If you need to touch files outside your scope, note it in your progress file and wait
>     7. Never use --force on git operations
file: `skill/ccpm/references/execute.md`
> - Conflicts are never auto-resolved — agents report them and pause.

### 4. instance: Task files carry machine-readable scheduling frontmatter (depends_on, parallel, conflicts_with) so an orchestrator can decide what runs concurrently; the main conversation acts as conductor while sub-agents hold implementation context (unmeasured).
file: `skill/ccpm/references/conventions.md`
> depends_on: []              # issue numbers this must wait for
> parallel: true              # can run concurrently with non-conflicting tasks
> conflicts_with: []          # issue numbers that touch the same files
file: `README.md`
> Each agent handles its own context in isolation. Your main conversation becomes the conductor — it never drowns in implementation details. Agents read from `.claude/epics/` and commit progress back through Git.

### 5. technique: `next.sh` computes ready tasks by grepping frontmatter, but the code only treats tasks with an empty depends_on as ready; its comment claims tasks whose dependencies are closed also qualify, which the code does not check.
file: `skill/ccpm/references/scripts/next.sh`
> # Find tasks that are open and have no dependencies or whose dependencies are closed
file: `skill/ccpm/references/scripts/next.sh`
>     # If no dependencies or empty, task is available
>     if [ -z "$deps" ] || [ "$deps" = "depends_on:" ]; then

### 6. instance: Anti-hallucination rules for generated context docs: mandatory self-verification checkpoints, evidence-based analysis, and an explicit marker for unverified assumptions (unmeasured; v1 commands, described only in the changelog).
file: `CHANGELOG.md`
>   - Added mandatory self-verification checkpoints in context commands
>   - Implemented evidence-based analysis requirements
>   - Added uncertainty flagging with `⚠️ Assumption - requires verification`
