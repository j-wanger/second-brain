---
repo: github__spec-kit
url: https://github.com/github/spec-kit
commit: ba8363f8ab56b2da456a81299cfdbfee1ef7b871
studied: 2026-11-16
files_read: [README.md, AGENTS.md, spec-driven.md, docs/concepts/complex-features.md, docs/concepts/spec-persistence.md, docs/concepts/sdd.md, templates/commands/specify.md, templates/commands/clarify.md, templates/commands/plan.md, templates/commands/analyze.md, templates/commands/converge.md, templates/commands/implement.md, templates/plan-template.md, newsletters/2026-June.md, newsletters/2026-August.md]
---
Spec Kit: a CLI plus slash-command prompt templates for many coding agents that drive spec-driven development (constitution, specify, clarify, plan, tasks, implement, analyze, converge), keeping spec, plan and task files as the agent's persistent source of intent.

## Items

### 1. idea: Prompt templates act as constraints on the model: forbid implementation detail in specs, demand explicit uncertainty markers instead of guesses, and attach checklists that work as unit tests for the generated document.
file: `spec-driven.md`
> The true power of these commands lies not just in automation, but in how the templates guide LLM behavior toward higher-quality specifications. The templates act as sophisticated prompts that constrain the LLM's output in productive ways:
file: `spec-driven.md`
> This prevents the common LLM behavior of making plausible but potentially incorrect assumptions. Instead of guessing that a "login system" uses email/password authentication, the LLM must mark it as `[NEEDS CLARIFICATION: auth method not specified - email/password, SSO, OAuth?]`.

### 2. technique: The specify prompt caps open questions at 3 `[NEEDS CLARIFICATION]` markers ranked by impact; the clarify prompt asks at most 5 questions, one at a time, each multiple-choice or answerable in 5 words or fewer.
file: `templates/commands/specify.md`
>        - **LIMIT: Maximum 3 [NEEDS CLARIFICATION] markers total**
>        - Prioritize clarifications by impact: scope > security/privacy > user experience > technical details
file: `templates/commands/clarify.md`
>     - Maximum of 5 total questions across the whole session.
>     - Each question must be answerable with EITHER:
>        - A short multiple‑choice selection (2–5 distinct, mutually exclusive options), OR
>        - A one-word / short‑phrase answer (explicitly constrain: "Answer in <=5 words").
file: `templates/commands/clarify.md`
>     - Present EXACTLY ONE question at a time.

### 3. idea: Long single implementation runs degrade as the context window fills (lost plan, ignored tasks, hallucination near compaction); scope each run to a task range or phase, or give sub-agents one task plus relevant plan excerpts.
file: `docs/concepts/complex-features.md`
> The underlying cause is context window exhaustion. When a single
> implementation run tries to hold the entire feature in context, the model
> degrades as the window fills. The fix is to scope each run so it stays well
> within context limits.
file: `docs/concepts/complex-features.md`
> Each sub-agent gets a focused context — one task plus the relevant plan
> excerpts — rather than the full feature context, so compaction never triggers
> in the main session.

### 4. technique: Progress state lives in the task file: the implement prompt marks finished tasks `[X]` in tasks.md, so a later invocation resumes where the previous one stopped.
file: `templates/commands/implement.md`
>    - **IMPORTANT** For completed tasks, make sure to mark the task off as [X] in the tasks file.
file: `docs/concepts/complex-features.md`
> Because completed tasks are marked `[X]` in `tasks.md`, the next
> `/speckit.implement` invocation picks up where you left off. This keeps each run

### 5. technique: Verification passes are write-restricted: analyze is strictly read-only and caps its report at 50 findings; converge's only permitted write is appending unmet work as new tasks, never rewriting spec, plan or code.
file: `templates/commands/analyze.md`
> **STRICTLY READ-ONLY**: Do **not** modify any files. Output a structured analysis report. Offer an optional remediation plan (user must explicitly approve before any follow-up editing commands would be invoked manually).
file: `templates/commands/analyze.md`
> Focus on high-signal findings. Limit to 50 findings total; aggregate remainder in overflow summary.
file: `templates/commands/converge.md`
> **APPEND-ONLY, NEVER REWRITE**: The command's **only** write is appending a new
> `## Phase N: Convergence` section to `tasks.md`. It MUST NOT:

### 6. technique: A project constitution acts as a gate in the plan prompt: the plan must pass a Constitution Check before research and again after design, erroring on unjustified violations; analyze treats constitution conflicts as CRITICAL.
file: `templates/plan-template.md`
> *GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*
file: `templates/commands/plan.md`
>    - Evaluate gates (ERROR if violations unjustified)
file: `templates/commands/analyze.md`
> **Constitution Authority**: The project constitution (`/memory/constitution.md`) is **non-negotiable** within this analysis scope. Constitution conflicts are automatically CRITICAL and require adjustment of the spec, plan, or tasks—not dilution, reinterpretation, or silent ignoring of the principle. If a principle itself needs to change, that must occur in a separate, explicit constitution update outside `__SPECKIT_COMMAND_ANALYZE__`.

### 7. finding: Third-party field reports relayed by the project: one user's 13 features grew specs to 12,931 lines (73% of a 17,590-line src/) and they left for a human-first harness; another judged roughly 30% of their work suited to it across four projects.
file: `newsletters/2026-August.md`
> - **chae_eun_ini** (velog, August 26, Korean) — a candid field report where 13 features grew `specs/` to 12,931 lines (73% of the 17,590-line `src/`); concludes the real problem was that finished spec docs left "nothing to decide, only to approve," and documents **moving off Spec Kit to a self-built human-first harness**. [\[velog.io\]](https://velog.io/@chae_eun_ini/Spec-Kit%EC%97%90%EC%84%9C-%EC%9E%90%EC%B2%B4-%EC%A0%9C%EC%9E%91-%ED%95%98%EB%84%A4%EC%8A%A4%EB%A1%9C-%EA%B7%B8-%EC%82%AC%EC%9D%B4-%EA%B3%BC%EB%8F%84%EA%B8%B0%EC%9D%98-%EA%B8%B0%EB%A1%9D)
file: `newsletters/2026-June.md`
> - **Russian**: a vc.ru field report trialed Spec Kit across four projects, concluding roughly 30% of the author's work suits it — strong on greenfield, weak on research and existing code. [\[vc.ru\]](https://vc.ru/ai/2974391-opyt-ispolzovaniya-spec-kit-na-proyektakh)
limits: single-author anecdotal reports summarized secondhand in the project newsletter; one project (13 features) and four projects respectively; no controls; agent and model not stated.
