---
repo: google__elephant-goldfish-model
url: https://github.com/google/elephant-goldfish-model
commit: 41bb0390caea70728cc2656f3f84fe9920122ce6
studied: 2026-11-16
files_read: [README.md, AGENTS.md, TESTING.md, docs/designs/architecture.md, docs/designs/review.md, docs/harnesses.md, docs/claude.md, skills/egm-review-loop/SKILL.md, skills/egm-resolve/SKILL.md, skills/egm-review/test_scenarios.yaml, skills/egm-bootstrap/SKILL.md, agents/synthesizer.md, .claude-plugin/agents/zoom_out.md, tests/unit/test_skill_load_limits.py, tests/unit/test_scenario_coverage.py, tests/integration/test_claude.py, tests/integration/opencode_native_probe.py, tests/integration/copilot_controlled_probe.py, docs/designs/bootstrap.md, docs/designs/synthesizer.md, docs/designs/drift_report.md, docs/designs/ask.md, docs/designs/draft.md, docs/designs/brainstorm.md, docs/designs/multi_harness_support.md, docs/designs/additional-harnesses.md, docs/verification/skill-discovery-316.md, docs/muse.md, docs/cursor.md, docs/copilot.md, docs/codex.md, docs/faq.md, skills/egm-review/SKILL.md, skills/egm-brainstorm/SKILL.md, skills/egm-drift-report/SKILL.md, skills/egm-review-loop/TEST.md, agents/comprehension.md, agents/synthesizer.md, agents/codebase_details.md, agents/design_critic.md, agents/style.md, agents/inventive_catalyst.md, resources/execution_instructions.md]
deepened: 2026-11-16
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

### 11. technique: The comprehension reviewer must first paraphrase what the document proposes; a section it cannot paraphrase is a Blocker and a wrong paraphrase is a finding, and the orchestrator skips the synthesizer for it so the author sees the paraphrase.
file: `agents/comprehension.md`
> 1. **Paraphrase First**: In your own words, write what the document proposes and how the existing system works, as the document describes it. If you cannot write a paraphrase of a section, report that section as a 🔴 Blocker. A list of undefined terms does not find a document whose terms are all defined but whose parts do not connect. The paraphrase does.
file: `agents/comprehension.md`
> The author compares it with the intent. A wrong paraphrase is a finding.
file: `skills/egm-review/SKILL.md`
> 1.  **Spawn the Reviewer Directly**: Spawn the `egm-comprehension` subagent
>     at `agents/comprehension.md` on `FeatureRange` & `DetailedRange` with no
>     document standard. Do not use the synthesizer: its report keeps only
>     findings, and the author must see the paraphrase.

### 12. technique: Reviewer persona prompts carry explicit false-positive exclusions: planned files are not missing references, general engineering terms are not undefined jargon, and a reviewer with nothing real to report says so instead of manufacturing findings.
file: `agents/codebase_details.md`
> **Proposed files are not findings.** An implementation plan lists files it will create. Their absence is not a defect. Apply Non-Existent References only to items the document says exist now.
file: `agents/comprehension.md`
> You do not know **this project**. You do know software. Flag a term only when it is specific to this project, team, or design and is not defined. Do not flag general engineering terms.
file: `agents/inventive_catalyst.md`
> If the architecture is already balanced and no true compromise is being accepted, explicitly output "No false compromise detected" rather than manufacturing speculative transforms.

### 13. technique: The document is split at a standard header into a feature range and a detailed range, and each range goes to a different reviewer set, so every reviewer audits only the part its lens applies to; the drafting skill writes that header so the split needs no manual line ranges.
file: `skills/egm-review/SKILL.md`
> 3.  **Discover Split Boundary**: Scan for the primary dividing header `##
>     Detailed Implementation Plan` (or standard synonyms: `## Implementation
>     Plan`, `## Work Breakdown`, `## Implementation Steps`).
file: `docs/designs/draft.md`
> 2.  **Detailed Range (`DetailedRange`)**: From `## Detailed Implementation Plan`
>     to EOF. Contains file targets, schemas, and test plans. Audited by the
>     **Implementation Readiness Reviewer** (`egm-implementation-readiness`) and
>     **Codebase Details Auditor** (`egm-codebase-details`).
file: `docs/designs/draft.md`
> Standardizing on the `## Detailed Implementation Plan` header allows automated
> boundary discovery without requiring manual line range configuration.

### 14. technique: The synthesizer may run two independent instances (A and B) of each requested reviewer and merge their findings, to raise recall against the run-to-run variance of sampled reviewers.
file: `agents/synthesizer.md`
> 1. **Subagent Spawning**: Launch the requested subagents in the `Reviewers` list (optionally launching two independent instances, A and B, for each reviewer to maximize finding recall and eliminate non-deterministic evaluation gaps).
file: `docs/designs/synthesizer.md`
> *   **Redundant Subagent Spawning (A/B Sampling)**: Launches two independent
>     instances of each requested reviewer (e.g., `Hostile Design Critic A` and
>     `Hostile Design Critic B`) to maximize finding recall and eliminate
>     non-deterministic evaluation gaps.

### 15. technique: Fresh-context reviewers get the target's linked local files automatically, but links outside the working directory and URLs need human approval, and approved URL pages are saved as local files because some reviewers cannot open URLs.
file: `skills/egm-review/SKILL.md`
> outside the working directory or is a URL, list those links in chat as
>     regular text, ask which to include, and end your turn; if no one can
>     answer, as in a headless run, leave them all out and keep going. Add only
>     approved ones and tell the user which were left out. Some reviewers cannot
>     open URLs, so save the raw page of each URL in `GoldfishContext` as a new
>     file in the working directory (or your harness's artifact directory) and
>     pass its absolute path instead.

### 16. instance: Codebase-documentation scouts read at most 50,000 bytes per directory and 300 lines per file, in priority order (interfaces, entry points, sources; tests ignored), and return JSON summaries so the orchestrator never holds raw code (unmeasured)
file: `docs/designs/bootstrap.md`
>     *   **Scout File Constraints**: The scout caps total data read per directory
>         at **50,000 bytes** to prevent context window bloat. Implementation
>         and schema files (e.g. `.cc`, `.py`, `.java`, `.go`, `.rs`, `.ts`) are
>         read up to a maximum of **300 lines** per file.
file: `docs/designs/bootstrap.md`
>     *   *Subagent Isolation vs. Direct File Reading*: Offloading file-level
>         reading to specialized `goldfish-explorer` scouts keeps the
>         Sub-Orchestrator's context window compact, as it only receives
>         structured JSON summaries rather than raw code files. This reduces token
>         overhead at the cost of subagent startup latency.
file: `docs/designs/bootstrap.md`
> 2.  **Parent Context Propagation**: When the Sub-Orchestrator processes parent
>     directory `P`, it propagates the compiled interface summaries of its child
>     subdirectories as prompt context when invoking the parent's
>     `goldfish-explorer` scout.

### 17. instance: Parallel agents writing into a shared human-edited workspace confine generated text to sentinel-marked blocks, run no version-control commands, and keep scratch state in per-agent private directories (unmeasured)
file: `docs/designs/bootstrap.md`
> *   **Idempotent Sentinel-Block Upserting**: Guarantee zero loss of human
>     operational documentation on existing `README.md` files by encapsulating
>     auto-generated DNC contracts inside explicit HTML sentinel markers
file: `docs/designs/bootstrap.md`
> *   **VCS Isolation**: Sub-Orchestrator workers and explorers must perform no
>     version control commands (e.g. `git add`, `git commit`). All filesystem
>     changes are written locally.
file: `docs/designs/bootstrap.md`
> *   **Temporary File Isolation**: Parallel workers sharing the workspace must
>     perform all status tracking, check-pointing, and log writing in independent,
>     worker-specific directories

### 18. instance: A help skill that runs with write tools in the main context reads only file names and two header lines from workspace artifacts, to limit planted-instruction exposure, and treats artifact presence as a hint, reporting an unknown stage rather than guessing (unmeasured)
file: `docs/designs/ask.md`
> *   **Instructions planted in workspace files.** Text inside a review report
>     could be read as instructions while write tools are present. Mitigation:
>     from the workspace, the skill reads only file names and the `Status:` and
>     `**Target:**` lines of one report.
file: `docs/designs/ask.md`
> File presence is a stage hint, not evidence that a workflow completed. A review
> report may be partial or left over from an earlier run. If the files do not
> establish the stage for the current target, the skill reports the stage as
> unknown, lists the artifacts it saw, and asks the user which run or target they
> mean.

### 19. technique: A drift-report skill compares each design doc against the current code one document at a time, reports only divergences in four categories, and asks the user to add explicit code links so later scans are cheaper; stale docs mislead later agents.
file: `skills/egm-drift-report/SKILL.md`
> the doc. Prompt the user to add missing links to the document to make
>         future detection cheaper.
file: `skills/egm-drift-report/SKILL.md`
> -   Read files liberally to ensure you are looking at the current state
>         of the code, not relying on memory.
>     -   Process the files sequentially to ensure the tool output buffer doesn't
>         overflow.
file: `docs/designs/drift_report.md`
> When a human or
>     AI agent consults an outdated spec to design a new feature, they make flawed
>     assumptions that lead to broken implementations.

### 20. technique: Interactive skills carry an anti-sycophancy block (stress-test by default, critique first, banned praise adjectives and apologies), and brainstorming must not spawn critics until the user confirms a 2-3 sentence anchored hypothesis.
file: `skills/egm-brainstorm/SKILL.md`
> 5.  **Default to Stress-Testing**: Never agree by default. Your primary
>     directive is to stress-test ideas, strategies, and opinions. Find the
>     weakest points, edge cases, and blind spots before affirming anything.
file: `skills/egm-brainstorm/SKILL.md`
> 12. **Banned Apologies**: You MUST NOT output polite apologies (e.g., "I
>     apologize," "I am sorry," "Forgive me") when challenged or corrected.
>     Instead, outline the corrected technical logic or trade-offs directly.
file: `docs/designs/brainstorm.md`
> *   Constructs a 2-3 sentence anchored hypothesis and requires explicit human
>     approval before spawning the subagent swarm.

### 21. finding: Shortening skill descriptions changed Codex CLI 0.166.0 automatic skill selection across nine prompts: three cases improved, but setup loaded extra skills and a custom review panel was missed; Claude Code 2.1.319 invoked no EGM skill, as its explicit-invocation policy requires.
file: `docs/verification/skill-discovery-316.md`
> Codex CLI 0.166.0 used one temporary EGM marketplace at a time. Selection
> required a successful read of the installed skill file. Global skills were
> still available. Each prompt asked for read-only work and disallowed
> starting reviewers. The candidate improved three cases but also loaded
> extra skills for setup and missed the custom review panel. Repeat those two
> cases before deciding whether to retain the shorter descriptions.
file: `docs/verification/skill-discovery-316.md`
> Claude Code 2.1.319 with Sonnet 5.5 loaded one generated EGM package per
> session. Both packages listed all seven EGM skills, and neither returned
> an EGM Skill tool invocation for any of the nine prompts. This matches
> the explicit invocation policy in both versions.
limits: one fresh session and one run per case; two cases flagged for repetition; the description changes were withdrawn; the Claude probe did not exercise explicit invocation or full workflows.

### 22. finding: Reviewer read-only declarations did not carry across hosts: Cursor CLI 2026.10.01's loader gave default permissions to `readonly: true` until `permissionMode` was added, and Muse 1.4.14 ignores Claude tool allowlists and rejected named reviewer spawns; the repo requires a negative mutation probe, not a prompt.
file: `docs/cursor.md`
> The selected CLI reference is `2026.10.01-e373342`, inspected on 2026-10-24.
file: `docs/cursor.md`
> one active rule in the relocated package. Initially, `readonly: true` alone
> registered default permissions. The added `permissionMode` field corrects that result.
> These are native parsing results, not interactive installation or runtime evidence.
file: `docs/muse.md`
> every agent tool projection is unsupported: Claude tool allowlists do not
> restrict Muse reviewers, so do not assume reviewers are read-only.
file: `docs/muse.md`
> On Muse 1.4.14 the named `egm/egm-*`
> definitions report `trusted_enabled` in the plugin inventory but spawning
> one is rejected (`agent_definition_unavailable`), so the general-purpose
> fallback is the working path in practice.
file: `docs/designs/multi_harness_support.md`
> * Effective child permissions and a negative probe showing mutation attempts
>   are blocked. A prompt asking for read-only behavior is insufficient.
limits: the Cursor result is offline loader parsing, not runtime enforcement, and does not identify the tested EGM commit; the Muse end-to-end run was headless with approvals simulated up front.
