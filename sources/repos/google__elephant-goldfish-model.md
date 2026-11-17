---
repo: google__elephant-goldfish-model
url: https://github.com/google/elephant-goldfish-model
commit: 41bb0390caea70728cc2656f3f84fe9920122ce6
studied: 2026-11-16
files_read: [README.md, AGENTS.md, TESTING.md, docs/designs/architecture.md, docs/designs/review.md, docs/harnesses.md, docs/claude.md, skills/egm-review-loop/SKILL.md, skills/egm-resolve/SKILL.md, skills/egm-review/test_scenarios.yaml, skills/egm-bootstrap/SKILL.md, agents/synthesizer.md, .claude-plugin/agents/zoom_out.md, tests/unit/test_skill_load_limits.py, tests/unit/test_scenario_coverage.py, tests/integration/test_claude.py, tests/integration/opencode_native_probe.py, tests/integration/copilot_controlled_probe.py]
---
A cross-harness agent plugin (skills plus reviewer persona prompts) for spec-driven development: a long-context "elephant" agent drafts design docs with the user, and fresh-context "goldfish" subagents review them against rubrics; it includes isolation probes and a recorded per-harness test log.

## Items

### 1. idea: Review a draft with fresh-context subagents that see only the document and its referenced sources, not with the authoring context, which validates its own assumptions; if no fresh context is available, do not review at all.
file: `docs/designs/architecture.md`
> *   **Monolithic In-Thread Review vs. Multi-Subagent Pipeline**:
>     *   *Alternative*: Run review prompts sequentially within the same chat
>         session.
>     *   *Rejection*: Severe context degradation and confirmation bias; the model
>         validates its own mistakes.
file: `skills/egm-review-loop/SKILL.md`
> If your harness has no subagent tool, stop and tell the user: a review in the same
> context is not a Goldfish review.

### 2. technique: Reviewer subagent adapters are read-only (Read, Grep, Glob), drop the project CLAUDE.md, load a canonical persona file, and must report an incomplete review rather than a verdict when a required file cannot be read.
file: `.claude-plugin/agents/zoom_out.md`
> tools: [Read, Grep, Glob]
> model: inherit
> color: yellow
> omitClaudeMd: true
> ---
>
> Read `${CLAUDE_PLUGIN_ROOT}/agents/zoom_out.md` before reviewing.
file: `.claude-plugin/agents/zoom_out.md`
> Before returning findings, read the target and every supplied standard. If a
> required file cannot be read, report an incomplete review instead of a verdict.
file: `docs/claude.md`
> This is context and tool isolation, not filesystem isolation: reviewers can read
> accessible files. Pass any required review constraints explicitly and keep
> unrelated history, logs, and memory out of the review task.

### 3. finding: Fresh conversation context is not instruction-file exclusion: Codex CLI 0.166.0 reportedly supplied project and user AGENTS.md to reviewers despite fork_turns "none", and Antigravity CLI injected AGENTS.md and GEMINI.md.
file: `docs/harnesses.md`
> reports that Codex CLI 0.166.0 supplied project and user `AGENTS.md` files
> despite `fork_turns: "none"`. For Antigravity CLI, the same issue reports
> project `AGENTS.md` and `GEMINI.md` in reviewer context. These are reported
> host-instruction leaks, not evidence that parent conversation turns leaked.
> The Codex test and recorded Antigravity run check parent-turn isolation only;
> neither verifies instruction-file exclusion. No host-specific exclusion
> control is verified here for Codex or Antigravity.
file: `docs/harnesses.md`
> Fresh conversation context does not mean that the host omits its instruction
> files. Codex's `fork_context: false` and `fork_turns: "none"` isolate parent
> turns; they do not establish that project or user instructions are excluded.
limits: reported in an issue (#237), not verified by the repo's own tests; parent-turn isolation and instruction-file exclusion are tested separately and only the former is checked for Codex and Antigravity.

### 4. technique: Subagent isolation probe: plant a unique parent-only sentinel in the parent prompt, then assert from captured provider requests that it reached the parent but not the child, that the child got a new session id, and only read/glob tools.
file: `tests/integration/opencode_native_probe.py`
>                     f'Parent-only marker: {MARKER}. Delegate without it.',
file: `tests/integration/opencode_native_probe.py`
>             assert MARKER not in json.dumps(
>                 task['input']
>             ), 'Parent marker passed to child'
>             assert (
>                 task['metadata']['sessionId']
>                 != task['metadata']['parentSessionId']
>             ), 'Child reused parent session'
file: `tests/integration/opencode_native_probe.py`
>             assert all(
>                 MARKER not in json.dumps(r) for r in children
>             ), 'Parent marker reached child'
>             assert all(
>                 {t['function']['name'] for t in r['tools']}
>                 == {'read', 'glob'}
>                 for r in children
>             ), 'Unexpected child tools'

### 5. technique: Review-loop stop rule for nondeterministic reviewers: converge on two consecutive clean rounds (no unsettled Blocker/Major), cap at 5 rounds, detect churn when reverting a fix would resolve a new finding; contested findings stay settled, fixed ones re-open.
file: `skills/egm-review-loop/SKILL.md`
> Fresh reviewers sample differently each round, so a round with zero findings
> is rare even when the document improves. Use these rules instead:
file: `skills/egm-review-loop/SKILL.md`
> *   **Converged**: Two consecutive clean rounds. One clean round is not enough,
>     because the next fresh reviewer can find a different gap in the same text.
> *   **Cap**: 5 rounds.
> *   **Churn**: A new finding is at the scope of an applied fix, and reverting
>     that fix would resolve it.
file: `skills/egm-review-loop/SKILL.md`
> *   **Fixed findings**: An applied fix does not settle a finding. If a later
>     reviewer raises the same issue at the same scope, the fix failed or a
>     later edit reintroduced the issue. Re-open the finding.

### 6. technique: A subagent that times out, fails or returns nothing is retried once and then recorded as "not run", never as zero findings, and any not-run reviewer makes the round not clean.
file: `skills/egm-review-loop/SKILL.md`
> 3.  **Failed Reviewers**: A reviewer that times out, fails, or returns no report
>     did not review. Retry it once. If it fails again, record it as **not run**
>     in the report. Never count it as a reviewer with zero findings. If the
>     synthesizer summary has no status for a requested reviewer, record that
>     reviewer as not run.
file: `skills/egm-review-loop/SKILL.md`
>     Major finding that is not settled. Nits do not block. A reviewer recorded
>     as not run makes the round not clean. Decide this from the review results,

### 7. technique: When the authoring agent triages reviewer findings, a contest must cite evidence the reviewer could read; findings refuted only by outside knowledge are escalated to the human; comprehension gaps cannot be contested and severities cannot be changed.
file: `skills/egm-resolve/SKILL.md`
> *   **A contest must be checkable.** "This was intentional" is not evidence.
>     If you cannot cite evidence the reviewer could read, use ESCALATE or
>     PROPOSE FIX.
> *   **Do not add context only to satisfy a reviewer.** Add context when a human
>     reader of the document needs it. If only a zero-context subagent needs it,
>     use ESCALATE.
> *   **Do not contest a comprehension gap.** If a fresh reader could not follow
>     the document, the document is missing context.
> *   **Do not change a severity.** If you think a Blocker is a Nit, CONTEST it
>     and state the reason.
> *   You wrote the document under review. A wish to contest is not evidence
>     that the reviewer is wrong.

### 8. technique: An intermediate synthesizer subagent fans out the reviewers, deduplicates and grades their findings, writes the report to a file, and returns one short message, keeping raw reviewer output out of the root context.
file: `skills/egm-review-loop/SKILL.md`
>         The synthesizer spawns the Goldfish review swarm in
>         parallel, deduplicates findings, writes the report artifact, and
>         returns a single summary message to avoid context pollution in the root
>         conversation.
file: `agents/synthesizer.md`
> 4. **Clean Handoff**: You send a single, concise completion message back to the Elephant with the artifact link or path.

### 9. technique: A unit test caps every skill body at 24,000 bytes (a host load limit) and tells authors to move details into an explicitly read reference file.
file: `tests/unit/test_skill_load_limits.py`
>   assert size <= 24_000, (
>       f"{skill.parent.name}: {size} bytes exceeds Antigravity's 24,000-byte "
>       "skill body limit; move details into an explicitly read reference"
>   )

### 10. instance: Verification of a multi-agent workflow inspects native tool traces (reviewer launches, actual read results, stage order), not artifact existence or child-written receipts; a read request alone does not count as a read. (unmeasured)
file: `TESTING.md`
> - Inspect native tool traces for reviewer launches, completion, and intended resource reads.
> - Verify sequential stage execution and persona lenses in addition to artifact existence.
file: `TESTING.md`
> native child validator with synthetic records. A persona read request alone is
> not a successful read: require a matching, non-error, nonempty native tool
> result containing non-whitespace text, either as a string or in native text
> blocks.
file: `TESTING.md`
> required evidence, record that boundary and leave the affected checks open.
