---
repo: agentskills__agentskills
url: https://github.com/agentskills/agentskills
commit: 69ef37e9424c0a7ea9dd2293b559e43ec8176379
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/specification.mdx, docs/client-implementation/adding-skills-support.mdx, docs/skill-creation/best-practices.mdx, docs/skill-creation/evaluating-skills.mdx, docs/skill-creation/optimizing-descriptions.mdx, docs/skill-creation/using-scripts.mdx, skills-ref/src/skills_ref/prompt.py, skills-ref/src/skills_ref/validator.py]
---
The Agent Skills open format specification (a skill is a folder with a SKILL.md of name, description and instructions, plus optional scripts, references and assets), with guides for skill authors and for agent clients that load skills, and a small Python reference validator and prompt generator.

## Items

### 1. idea: Load agent capabilities by progressive disclosure in three tiers: a name+description catalog at session start (~50-100 tokens per skill), the full instructions (<5000 tokens recommended) on activation, and bundled resources only when the instructions reference them.
file: `docs/client-implementation/adding-skills-support.mdx`
> | 1. Catalog | Name + description | Session start | ~50-100 tokens per skill |
> | 2. Instructions | Full `SKILL.md` body | When the skill is activated | &lt;5000 tokens (recommended) |
> | 3. Resources | Scripts, references, assets | When the instructions reference them | Varies |
file: `docs/specification.mdx`
> Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files.

### 2. technique: The reference library renders the catalog as an `<available_skills>` XML block of name, escaped description and absolute SKILL.md location; unlike the client guide's advice to omit the catalog when empty, it emits an empty block.
file: `skills-ref/src/skills_ref/prompt.py`
> if not skill_dirs:
> return "<available_skills>\n</available_skills>"
file: `skills-ref/src/skills_ref/prompt.py`
> lines.append("<description>")
> lines.append(html.escape(props.description))
> lines.append("</description>")
file: `docs/client-implementation/adding-skills-support.mdx`
> If no skills are discovered, omit the catalog and behavioral instructions entirely. Don't show an empty `<available_skills/>` block or register a skill tool with no valid options — this would confuse the model.

### 3. idea: Exempt loaded instructions from context compaction, since losing them degrades the agent silently; wrap them in identifying tags so the pruner can find them, and skip re-injecting an already-loaded skill.
file: `docs/client-implementation/adding-skills-support.mdx`
> If your agent truncates or summarizes older messages when the context window fills up, **exempt skill content from pruning**. Skill instructions are durable behavioral guidance — losing them mid-conversation silently degrades the agent's performance without any visible error.
file: `docs/client-implementation/adding-skills-support.mdx`
> - The harness can identify skill content during context compaction ([Step 5](#step-5-manage-skill-context-over-time))

### 4. idea: Shape the model's choice set rather than block afterwards: hide disabled or denied skills from the catalog entirely, and constrain the activation tool's name parameter to an enum of valid names so it cannot hallucinate one.
file: `docs/client-implementation/adding-skills-support.mdx`
> **Hide filtered skills entirely** from the catalog rather than listing them and blocking at activation time. This prevents the model from wasting turns attempting to load skills it can't use.
file: `docs/client-implementation/adding-skills-support.mdx`
> If you use a dedicated activation tool, constrain the `name` parameter to the set of valid skill names (e.g., as an enum in the tool schema). This prevents the model from hallucinating nonexistent skill names.

### 5. idea: Instructions shipped inside a repository are untrusted input to the agent's context; gate loading of project-level skills on the user marking the folder trusted.
file: `docs/client-implementation/adding-skills-support.mdx`
> Project-level skills come from the repository being worked on, which may be untrusted (e.g., a freshly cloned open-source project). Consider gating project-level skill loading on a trust check — only load them if the user has marked the project folder as trusted. This prevents untrusted repositories from silently injecting instructions into the agent's context.

### 6. idea: Evaluate trigger descriptions like a classifier: ~20 labelled queries with near-miss negatives, 3 runs per query scored as a trigger rate against a 0.5 threshold, a fixed ~60/40 train/validation split, and the best iteration chosen by validation pass rate.
file: `docs/skill-creation/optimizing-descriptions.mdx`
> Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn't.
file: `docs/skill-creation/optimizing-descriptions.mdx`
> Model behavior is nondeterministic — the same query might trigger the skill on one run but not the next. Run each query multiple times (3 is a reasonable starting point) and compute a **trigger rate**: the fraction of runs where the skill was invoked.
>
> A should-trigger query passes if its trigger rate is above a threshold (0.5 is a reasonable default).
file: `docs/skill-creation/optimizing-descriptions.mdx`
> - **Train set (~60%)**: the queries you use to identify failures and guide improvements.
> - **Validation set (~40%)**: queries you set aside and only use to check whether improvements generalize.
file: `docs/skill-creation/optimizing-descriptions.mdx`
> The most valuable negative test cases are **near-misses** — queries that share keywords or concepts with your skill but actually need something different.

### 7. idea: Evaluate added agent instructions against a no-instructions baseline in clean contexts, recording tokens and duration alongside pass rate so the cost is visible, and drop assertions that pass in both configurations.
file: `docs/skill-creation/evaluating-skills.mdx`
> The core pattern is to run each test case twice: once **with the skill** and once **without it** (or with a previous version). This gives you a baseline to compare against.
file: `docs/skill-creation/evaluating-skills.mdx`
> Each eval run should start with a clean context — no leftover state from previous runs or from the skill development process.
file: `docs/skill-creation/evaluating-skills.mdx`
> - **Remove or replace assertions that always pass in both configurations.** These don't tell you anything useful — the model handles them fine without the skill. They inflate the with-skill pass rate without reflecting actual skill value.

### 8. idea: Design tools for agent callers: no interactive prompts, structured data on stdout and diagnostics on stderr, idempotent retries, and bounded output by default, because harnesses truncate tool output beyond roughly 10-30K characters.
file: `docs/skill-creation/using-scripts.mdx`
> Agents operate in non-interactive shells — they cannot respond to TTY prompts, password dialogs, or confirmation menus. A script that blocks on interactive input will hang indefinitely.
file: `docs/skill-creation/using-scripts.mdx`
> - **Idempotency.** Agents may retry commands. "Create if not exists" is safer than "create and fail on duplicate."
file: `docs/skill-creation/using-scripts.mdx`
> - **Predictable output size.** Many agent harnesses automatically truncate tool output beyond a threshold (e.g., 10-30K characters), potentially losing critical information. If your script might produce large output, default to a summary or a reasonable limit, and support flags like `--offset` so the agent can request more information when needed.

### 9. idea: Put only what the agent would get wrong into its instructions; the highest-value content is a gotchas list of environment facts that defy reasonable assumptions, grown from each correction, and over-comprehensive instructions can hurt.
file: `docs/skill-creation/best-practices.mdx`
> Ask yourself about each piece of content: "Would the agent get this wrong without this instruction?" If the answer is no, cut it.
file: `docs/skill-creation/best-practices.mdx`
> The highest-value content in many skills is a list of gotchas — environment-specific facts that defy reasonable assumptions.
file: `docs/skill-creation/best-practices.mdx`
> Overly comprehensive skills can hurt more than they help — the agent struggles to extract what's relevant and may pursue unproductive paths triggered by instructions that don't apply to the current task.
