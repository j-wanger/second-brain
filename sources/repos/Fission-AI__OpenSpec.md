---
repo: Fission-AI__OpenSpec
url: https://github.com/Fission-AI/OpenSpec
commit: 2bd5bc3be964404657439f538857fcdf550f7398
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, docs/agent-contract.md, docs/how-commands-work.md, docs-lab/reference/architecture/design-decisions.md, skills/openspec-verify-change/SKILL.md, src/core/artifact-graph/state.ts, src/core/artifact-graph/graph.ts, src/core/artifact-graph/instruction-loader.ts, src/core/project-config.ts, src/core/references.ts, src/core/templates/workflows/apply-change.ts, schemas/spec-driven/schema.yaml, openspec/work/AGENTS.md, openspec/work/README.md, openspec/work/simplify-context-and-workspace-model/runbook.md, openspec/work/simplify-context-and-workspace-model/capstone/gauntlet.md, openspec/work/simplify-context-and-workspace-model/capstone/technical-audits.md, openspec/work/simplify-context-and-workspace-model/capstone/usability-audits.md, openspec/work/simplify-context-and-workspace-model/capstone/release-readiness.md, openspec/work/simplify-context-and-workspace-model/capstone/journeys.md, openspec/work/simplify-context-and-workspace-model/slices/store-rename-and-guidance/dogfood-transcript.md, openspec/explorations/explore-workflow-ux.md, openspec/initiatives/context-store-and-initiatives/decisions.md, openspec-parallel-merge-plan.md, docs-lab/Notes.md, docs/reviewing-changes.md, skills/openspec-explore/SKILL.md, src/core/working-set.ts, src/core/change-status-policy.ts, openspec/changes/archive/2025-10-14-slim-root-agents-file/proposal.md, openspec/changes/archive/2026-02-17-add-verify-skill/design.md, openspec/changes/archive/2025-10-14-improve-agent-instruction-usability/proposal.md]
---
OpenSpec is a spec-driven development framework for coding agents: a CLI (the "engine") that owns change folders, artifact dependencies and delta-spec merging, plus generated skills/slash commands (the "steering wheel") that tell 30+ agent tools to drive that CLI.

## Items

### 1. technique: Planning artifacts form a dependency graph; an artifact counts as done when its output file exists, and the CLI returns ready artifacts in schema declaration order so the first one is what the agent writes next.
file: `src/core/artifact-graph/state.ts`
> * Detects which artifacts are completed by checking file existence in the change directory.
file: `src/core/artifact-graph/graph.ts`
>       const allDepsCompleted = artifact.requires.every(req => completed.has(req));
>       if (allDepsCompleted) {
>         ready.push(artifact.id);
>       }
>     }
>
>     // Declaration order: deterministic, and the first entry is the artifact the
>     // schema wants written next.

### 2. technique: Per-artifact instructions are assembled just in time from project context, artifact-specific rules and the schema template, kept as separate fields rather than prepended to the template.
file: `src/core/artifact-graph/instruction-loader.ts`
> * Instruction injection order:
> * 1. <context> - Project context from config (if present)
> * 2. <rules> - Artifact-specific rules from config (if present)
> * 3. <template> - Schema's template content
file: `src/core/artifact-graph/instruction-loader.ts`
>   // Extract context and rules as separate fields (not prepended to template)

### 3. technique: Injected project context and the cross-repo reference index share a 50KB hard cap; when over, a binary search keeps the longest spec-list prefix that fits and adds a warning naming the command that lists the rest.
file: `src/core/project-config.ts`
> export const MAX_CONTEXT_SIZE = 50 * 1024; // 50KB hard limit, shared with the references index
file: `src/core/references.ts`
>     // Budget the real rendering: keep the longest spec-list prefix whose
>     // full rendered index stays under the cap. The truncation warning
>     // itself is exempt (added after the size decision — no oscillation).
file: `src/core/references.ts`
>           `Referenced store '${id}' index truncated at the 50KB budget (${low} of ${specs.length} specs listed).`,
>           `List the rest directly: openspec list --specs --store ${id}`

### 4. idea: Keep user-supplied guidance separate from tool-controlled state in an agent's inputs: guidance never counts as evidence, never replaces the built-in instruction and never unblocks a blocked state, and conflicts are reported rather than silently resolved.
file: `src/core/templates/workflows/apply-change.ts`
>    Keep both fields separate from CLI-returned state, missing artifacts, tasks,
>    progress, \`contextFiles\`, and the built-in \`instruction\`. They are not
>    evidence of task completion, do not replace the built-in instruction, and do
>    not permit bypassing a blocked state. If context conflicts with the built-in
>    instruction, an explicit user choice, or a CLI-controlled value, report the
>    conflict and preserve the controlling value.

### 5. idea: An agent-run verification report must separate "not verified" (missing evidence) from "not applicable" and from passing; a skipped check is never scored as a pass.
file: `skills/openspec-verify-change/SKILL.md`
>    In each Status cell, report the results of checks that ran and `Not verified (<reason>)` for every skipped check. If all checks in a dimension were skipped, start the cell with `Not verified`. Never score a skipped check as passing. Treat every not verified or partially verified check as skipped in the final assessment.

### 6. instance: A CLI built for agents emits exactly one JSON document on stdout per invocation, sends human prose to stderr, and reports every problem in one diagnostic envelope with a stable code and an actionable fix (unmeasured)
file: `docs/agent-contract.md`
> - **One JSON document per invocation.** In `--json` mode, stdout carries exactly one JSON document (2-space pretty-printed). Human prose, spinners, and the store banner go to stderr.
file: `docs/agent-contract.md`
>   "fix": "one actionable sentence/command (optional)"

### 7. instance: A skill behaves differently when the agent auto-selected it versus when the user invoked it, and never creates project state as a side effect (unmeasured)
file: `skills/openspec-verify-change/SKILL.md`
> - **Auto-selected**: you chose this workflow yourself, without the user naming OpenSpec, naming this skill, or running its slash command. Stop using OpenSpec and answer the request normally, as you would with no OpenSpec installed. Do not ask them to set anything up and do not mention OpenSpec setup.
file: `skills/openspec-verify-change/SKILL.md`
> In both branches, never create the root as a side effect: do not run `openspec init` until the user asks for it, do not hand-create `openspec/` files, and do not let a command create it.

### 8. instance: A multi-hundred-turn autonomous run is driven by a goal condition plus a runbook: each turn re-reads the roadmap files and trusts them over conversation memory, does one coherent unit, and ends with an explicit status block for the goal evaluator (unmeasured)
file: `openspec/work/simplify-context-and-workspace-model/runbook.md`
> 1. Read `roadmap.md` — Progress At A Glance, the next-incomplete-item
>    pointer, and the current slice's section. Read `goal.md` and `AGENTS.md`
>    if not already in context. Trust the files over conversation memory;
>    context may have been compacted.
file: `openspec/work/simplify-context-and-workspace-model/runbook.md`
> - One coherent unit per turn: a spec with its reviews, a plan with its
>   reviews, an implementation checkpoint, or a review-and-fix cycle.
> - End every turn with an explicit status block stating: current slice and
>   step, what was produced this turn, review verdicts, test-suite state, any
>   `Decided autonomously` entries, and what the next turn does. The goal
>   evaluator only sees what the transcript surfaces — state progress
>   plainly, never implicitly.

### 9. idea: When an unattended agent hits a decision nobody locked, it should decide consistently with the locked decisions, log the call under a searchable review marker with its rationale, and continue, neither stopping to ask nor deciding silently
file: `openspec/work/simplify-context-and-workspace-model/runbook.md`
> 1. Make the call most consistent with the locked decisions, the guardrails,
>    and the goal ("Specs are what is true. Work is what is in motion.").
> 2. Record it the same day in the roadmap changelog under a clearly marked
>    line: `Decided autonomously (review me): ...` with the rationale.
> 3. Continue. Do not stop to ask; do not silently decide either — the
>    changelog marker is the user's review surface.

### 10. instance: Each slice gets an adversarial-agent plus second-vendor review of its spec and of its plan, then three independent non-editing reviewers after implementation (spec compliance, code review, second-vendor CLI), and only then a serial simplify pass that edits (unmeasured)
file: `openspec/work/simplify-context-and-workspace-model/runbook.md`
> 2. **Spec review** — run in parallel (Workflow for the agents, Bash for
>    codex): one adversarial review agent + one codex CLI review. Fold all
>    findings; record the round in the roadmap changelog.
file: `openspec/work/simplify-context-and-workspace-model/runbook.md`
> 6. **Post-implementation review**, three independent mechanisms in
>    parallel (none of them edits):
>    - a spec-compliance agent (Workflow) checking the implementation against
>      the slice spec scenario by scenario;
>    - the `/code-review` skill at high effort for correctness findings;
>    - a codex CLI review of the commit range.
>    Fix all P1/P2 findings and cheap P3s; re-run the full suite.
> 7. **Quality pass**: run `/simplify` on the changed code — serial, after
>    correctness fixes land, because it edits the working tree. Re-run the
>    full suite; commit.

### 11. finding: After every slice had passed its own reviews, a whole-delta review gauntlet still found 2 P1 and 13 P2 confirmed defects; the 32-agent adversarial workflow gave 25 confirmed findings plus 7 completeness gaps, and 12/12 code-review candidates were confirmed
file: `openspec/work/simplify-context-and-workspace-model/capstone/gauntlet.md`
> Run 2026-06-11 over `origin/main...HEAD` with four mechanisms:
> `/code-review` at max effort (3 finder fan-outs + a 12-candidate
> verification pass + gap sweep), a 32-agent adversarial Workflow
> (six lenses × refute-style verification + completeness critic), a
> codex whole-delta review, and the audits' queued items. Every finding
> below was CONFIRMED (most live-reproduced). Status column tracks the
> fix round.
file: `openspec/work/simplify-context-and-workspace-model/capstone/gauntlet.md`
> - Workflow (32 agents, 6 lenses, refute-style verification): 25
>   confirmed findings + 7 completeness gaps — all triaged above.
> - /code-review max: 12/12 candidates CONFIRMED by the verification
>   pass (3 cross-finding violations of the code's own documented
>   invariants) + 6 gap-sweep finds — all triaged above.
file: `openspec/work/simplify-context-and-workspace-model/capstone/release-readiness.md`
>   (/code-review max, a 32-agent adversarial Workflow, codex,
>   completeness critic); 2 P1 + 13 P2 findings, **all fixed in 37ad867
limits: one branch and one run; the mechanisms' findings overlap and are not attributed per mechanism in the P1/P2 table; no false-positive rate reported beyond "every finding below was CONFIRMED".

### 12. finding: Cold-start dogfood: a fresh headless agent given one plain prompt and only `--help` output found the registered store and created the change in six tool calls; a second cold run with a different vendor's agent also passed
file: `openspec/work/simplify-context-and-workspace-model/slices/store-rename-and-guidance/dogfood-transcript.md`
> Six tool calls: top-level help → store group help + `store list`
> (discovered `team-context`) → command help → one store-scoped creation.
> No initiative or workspace command was invoked at any point.
file: `openspec/work/simplify-context-and-workspace-model/capstone/journeys.md`
> A fresh codex headless session (gpt-5.5, medium reasoning) in a scratch
> world: a `billing-app` TypeScript project, the `openspec` CLI on PATH,
> isolated XDG state, and ONLY the vague prompt "set up planning in a
> separate repo for this project... discover how it works from its
> --help output." No insider knowledge.
limits: one run per journey (n=1 each); first run used `claude -p` with `--max-turns 25`, model not stated; second used gpt-5.5 at medium reasoning.

### 13. finding: An error-catalog walk of 55 likely wrong turns on new CLI paths, judged for actionable, honest, correctly-exiting errors on human and JSON surfaces, found 9 failures, including JSON-mode errors that printed no JSON document for agents to parse
file: `openspec/work/simplify-context-and-workspace-model/capstone/usability-audits.md`
> ## Error-catalog walk: 55 wrong turns, 46 pass, 9 fail
file: `openspec/work/simplify-context-and-workspace-model/capstone/technical-audits.md`
> one is gauntlet-grade (P2): in `--json` mode, unknown/ambiguous-item
> paths in `validate`/`show` and thrown errors in `status`/
> `instructions` print stderr only and exit 1 WITHOUT a JSON document —
> agents parsing stdout get nothing. Queued for the gauntlet fix round.
limits: one walk on one branch head (13 walk families); the full table is not committed ("preserved in the audit transcript").

### 14. technique: Repo-supplied text rendered into agent instructions is flattened to one line with control and bidi characters removed and capped, and the instruction envelope's own tags are escaped so cloned content cannot close a data block or forge one carrying authority
file: `src/core/references.ts`
>  * Strings rendered into agent guidance can come from cloned content
>  * (spec directory names, Purpose lines, config-declared remotes). One
>  * line in, one line out: control characters and newlines must never
>  * let hostile content forge instruction lines (slice 6.1 hardening).
file: `src/core/references.ts`
>  * Neutralize the envelope's own tags - opening and closing - in repo-supplied
>  * text, so it cannot close the block that frames it as data nor forge a new
>  * block that carries authority.
>  *
>  * Deliberately narrow: only this fixed vocabulary is touched. Escaping every
>  * angle bracket also works, but it mangles ordinary content for everyone.
file: `openspec/work/simplify-context-and-workspace-model/capstone/gauntlet.md`
> | G8 | Prompt-injection surface: target `remote` strings, referenced-store spec ids (raw directory names), and Purpose summaries render verbatim into `<referenced_stores>`/instruction output — newlines/control chars from a hostile clone can forge instruction lines. | **fixed** (37ad867; live re-verified) |

### 15. technique: Status output gives the agent exactly one next step as a ready-to-run command carrying the selected store flag, plus the allowed edit roots and a constraint to ask the user before editing any other repository
file: `src/core/change-status-policy.ts`
>  * The one next action for a change, in both the forms the CLI needs.
>  *
>  * `sentence` is what the JSON `nextSteps` contract publishes; `command` is the
>  * bare command the text surface prints. Both are built here so the two
>  * surfaces can never name a different next step.
file: `src/core/change-status-policy.ts`
>         `${planning} Implementation edits go in ${implementationRoot}, the project on the current path that declares this store; ask the user before editing any other repository.`,

### 16. finding: With requirement-level replace semantics, two parallel changes to the same requirement lost data: archiving the second silently dropped the scenario the first had added, with no warning; the proposed fix stores a base fingerprint and blocks archive on divergence
file: `openspec-parallel-merge-plan.md`
> - When Change B archives, `buildUpdatedSpec` sees a `MODIFIED` block for `Slash Command Configuration` and replaces the requirement with the four-scenario variant shipped in that change. Because that file never learned about Windsurf, the Windsurf scenario disappears.
> - There is no warning, diff, or conflict indicator—the archive completes successfully, and the source-of-truth spec now omits a shipped scenario.
file: `openspec-parallel-merge-plan.md`
> 2. **Validate fingerprints during archive.**
>    - Before `buildUpdatedSpec` mutates specs, recompute the requirement hash from the live spec.
>    - If the hash differs from the stored base, abort and instruct the user to rebase. This makes the destructive path impossible.
limits: one observed pair of changes; the remediation is a plan, and no base-requirement fingerprint check was found in `src/core/archive.ts` at this commit.

### 17. idea: A thinking-mode agent may read and investigate freely but must not write; answering design questions is never consent to write, so before the first write it names the files and asks a yes/no question answered in a separate message, and it does not ask the user facts it can verify
file: `skills/openspec-explore/SKILL.md`
> **IMPORTANT: Explore mode is for thinking, not implementing.** You may read files, search code, investigate the codebase, and run read-only commands or tools without confirmation, but you must NEVER write code or implement features. If the user asks you to implement something, do not start it here: say that explore mode does not implement, and point them at `/openspec-propose`, which turns the discussion into a change. The work happens from that change, never from explore mode. You MAY create or update OpenSpec change artifacts (proposals, designs, specs) within a confirmed scope—that's capturing thinking, not implementing. Answering design or clarifying questions is never consent to write. Before the first write-capable action, name the artifacts or files you would change and what you would do, ask a direct yes/no question, and wait for the user's confirmation in a separate message. Confirmation covers only the scope you described; ask again before expanding it. An explicit request from the user to capture the exploration as a new change is itself that confirmation, covering the change and the change artifacts the request names; scaffold it first as described below.
file: `skills/openspec-explore/SKILL.md`
> Before asking a factual question, follow the context discovery below and inspect relevant OpenSpec artifacts, source, tests, docs, and configuration. Do not ask the user to repeat facts you can verify. Summarize relevant findings without reproducing private context or rules. If evidence is missing, conflicting, or inaccessible, state that limitation and ask only for the clarification needed to proceed.

### 18. instance: Agent instructions keep one source: the root AGENTS.md/CLAUDE.md became a short hand-off pointing to the full file because two copies drifted, and skills are generated from package templates; installed skills still went stale against the templates (unmeasured)
file: `openspec/changes/archive/2025-10-14-slim-root-agents-file/proposal.md`
> The project root currently receives a full copy of the OpenSpec agent instructions, duplicating the content that also lives in `openspec/AGENTS.md`. When teams edit one copy but not the other, the files drift and onboarding assistants see conflicting guidance.
file: `openspec/changes/archive/2026-02-17-add-verify-skill/design.md`
> 2. **Maintainability**: Template functions in `skill-templates.ts` are the single source of truth. Changes to skill definitions automatically propagate to all users when they re-run setup.
file: `docs-lab/Notes.md`
> Product issue, not docs: the installed skills in this repo are stale against the current
> templates. `.claude/skills/openspec-archive-change/SKILL.md` has no `openspec instructions`
> call at all, while `src/core/templates/workflows/archive-change.ts:40` instructs one; the
> installed apply skill also doesn't mention the `context`/`operationGuidance` fields in the
> JSON it reads. So config injection reaches the CLI output, but a stale skill never tells
> the agent to consume it. Running `openspec update` should refresh them.

### 19. instance: Because agents fumbled proposal formatting when templates sat mid-document, the agent instructions were reordered to put file formats and copy-paste templates first, with a pre-validation checklist of common pitfalls (unmeasured)
file: `openspec/changes/archive/2025-10-14-improve-agent-instruction-usability/proposal.md`
> Agents fumble proposal formatting because the essential Markdown templates and formatting rules are buried mid-document. Reorganizing `openspec/AGENTS.md` with a prominent quick-reference and embedded examples will help assistants follow the process without guesswork.
file: `openspec/changes/archive/2025-10-14-improve-agent-instruction-usability/proposal.md`
> - Add a pre-validation checklist that highlights the most common formatting pitfalls before running `openspec validate`.

### 20. instance: Agent work is layered goal → roadmap → slice, where each slice's spec says what must be true, its plan how, and its result what actually happened; the result is evidence, never the source of current intent (unmeasured)
file: `openspec/work/README.md`
> spec.md says what must be true.
> plan.md says how we intend to get there.
> result.md says what actually happened.
file: `openspec/work/README.md`
> Create or update `result.md` when implementation or verification has happened.
> Do not use it as the source of truth for current intent.

### 21. idea: Good human UX is usually good agent UX; agents need clear intent, discoverable state, unambiguous next actions and structured output, so design a tool from what the human asks for and what the agent must discover, decide and report
file: `openspec/work/AGENTS.md`
> - Agents: they need clear intent, discoverable state, unambiguous next actions,
>   and enough structured output to act safely.
>
> Good human UX is usually good agent UX. A flow that is easy for a human to ask
> for and understand is usually easier for an agent to execute, verify, and
> explain.

### 22. idea: Review an agent's plan before code, reading in the order that lets you stop earliest (intent, then requirements, then tasks), and look hardest for what is missing, since the agent faithfully writes down only what you said
file: `docs/reviewing-changes.md`
> The bet is simple: catching a wrong turn in a one-paragraph plan is nearly free. Catching the same wrong turn in 300 lines of code is not. Review is where you collect on that bet.
file: `docs/reviewing-changes.md`
> - **The most valuable catch of all: what's missing.** The AI faithfully writes down what you *said*. Your job is to notice what you *forgot* to say. If you cared most about the OS-preference case and no scenario mentions it, that's the review paying for itself.

### 23. finding: Dropped verifying a removed requirement by searching the codebase from its heading alone, where finding nothing passes; differently worded implementations read as clean removals. Now reads the baseline first, else reports not verified (the case to avoid)
file: `CHANGELOG.md`
> The verify workflow now reads a REMOVED requirement's baseline from the main spec before searching the codebase for it. A REMOVED delta block carries only the requirement name plus its Reason and Migration notes, so the search started from the heading alone - and because finding nothing is the passing result for a removal, an implementation written in different vocabulary read as a clean removal. When the baseline cannot be recovered from the main spec or that file's history - including a baseline that only restates its own title - Spec Coverage is now reported as not verified for that entry and the search is skipped, instead of passing.
limits: none stated

### 24. finding: Dropped a skill handing spec sync to a background task and archiving immediately; the archive moved specs out from under the sync, specs were never updated, yet the summary said synced. Sync now runs inline, checked first (the case to avoid)
file: `CHANGELOG.md`
> the generated `openspec-archive-change` skill (and the matching `opsx:archive` command) handed the spec sync to a background task and then moved the change folder immediately. The archive could move the delta specs out from under the running sync: the change ended up archived, `openspec/specs/` was never updated, and the summary still reported `Specs: ✓ Synced`. The sync now runs inline, and the archive only proceeds once every capability with a delta spec has been checked against it
limits: none stated

### 25. finding: Dropped embedding one-line "common artifact patterns" in a skill prompt; agents followed those shortcuts instead of a custom schema's instruction field whenever artifact names looked familiar. The instruction field is now stated as authoritative (the case to avoid)
file: `CHANGELOG.md`
> **Custom schema instructions are no longer overridden by hard-coded spec-driven patterns** — the `openspec-continue-change` skill/command embedded one-line "common artifact patterns" for proposal.md, specs, design.md, and tasks.md, so agents followed those shortcuts instead of the schema's `instruction` field whenever a custom schema reused familiar artifact names. The templates now state that the `instruction` field is the authoritative guidance
limits: none stated (one issue, #777)

### 26. instance: Dropped instructing the agent to plan all capability spec files before writing any; a large change sat silent until all were planned and an interrupted run lost everything. Each file is now written as soon as drafted (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> The specs instruction now tells the agent to write each capability's spec file as soon as it has drafted it, announcing each one first, instead of planning all of them before writing any. A change with many capabilities no longer sits silent until every file is planned, and an interrupted run keeps the files it already wrote.
