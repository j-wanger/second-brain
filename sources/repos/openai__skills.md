---
repo: openai__skills
url: https://github.com/openai/skills
commit: 49f948faa9258a0c61caceaf225e179651397431
studied: 2026-11-16
files_read: [README.md, contributing.md, skills/.system/skill-creator/SKILL.md, skills/.system/skill-creator/scripts/quick_validate.py, skills/.curated/define-goal/SKILL.md, skills/.curated/gh-fix-ci/SKILL.md]
---
A (now deprecated) catalog of Agent Skills for Codex: folders of SKILL.md instructions, scripts, references and assets, including a skill for authoring skills.

## Items

### 1. idea: The context window is shared, so agent instructions should carry only what the model does not already know; justify each paragraph by its token cost.
file: `skills/.system/skill-creator/SKILL.md`
> The context window is a public good. Skills share the context window with everything else Codex needs: system prompt, conversation history, other Skills' metadata, and the actual user request.
> 
> **Default assumption: Codex is already very smart.** Only add context Codex doesn't already have. Challenge each piece of information: "Does Codex really need this explanation?" and "Does this paragraph justify its token cost?"

### 2. instance: Skills use three-level progressive disclosure: metadata always in context (~100 words), body on trigger (<5k words, under 500 lines), bundled resources only as needed; scripts can run without being read. (unmeasured)
file: `skills/.system/skill-creator/SKILL.md`
> 1. **Metadata (name + description)** - Always in context (~100 words)
> 2. **SKILL.md body** - When skill triggers (<5k words)
> 3. **Bundled resources** - As needed by Codex (Unlimited because scripts can be executed without reading into context window)
file: `skills/.system/skill-creator/SKILL.md`
> Keep SKILL.md body to the essentials and under 500 lines to minimize context bloat.

### 3. idea: Match instruction specificity to task fragility: prose for open tasks, parameterized scripts where a pattern exists, fixed scripts where operations are fragile or must be consistent.
file: `skills/.system/skill-creator/SKILL.md`
> **High freedom (text-based instructions)**: Use when multiple approaches are valid, decisions depend on context, or heuristics guide the approach.
> 
> **Medium freedom (pseudocode or scripts with parameters)**: Use when a preferred pattern exists, some variation is acceptable, or configuration affects behavior.
> 
> **Low freedom (specific scripts, few parameters)**: Use when operations are fragile and error-prone, consistency is critical, or a specific sequence must be followed.

### 4. technique: A skill validator enforces the routing metadata: name at most 64 characters and description at most 1024 characters with no angle brackets, since the description alone decides when the skill triggers.
file: `skills/.system/skill-creator/scripts/quick_validate.py`
> MAX_SKILL_NAME_LENGTH = 64
file: `skills/.system/skill-creator/scripts/quick_validate.py`
>         if "<" in description or ">" in description:
>             return False, "Description cannot contain angle brackets (< or >)"
>         if len(description) > 1024:
file: `skills/.system/skill-creator/SKILL.md`
> - **Frontmatter** (YAML): Contains `name` and `description` fields. These are the only fields that Codex reads to determine when the skill gets used, thus it is very important to be clear and comprehensive in describing what the skill is, and when it should be used.

### 5. idea: Before long-running agent work, turn intent into a goal with a verifiable threshold, scope bounds and a stop-and-ask condition; reject pure activity goals.
file: `skills/.curated/define-goal/SKILL.md`
> Before `create_goal`, the objective should answer:
> 
> - What concrete thing will be true when this is done?
> - What evidence will prove it?
> - What quantitative or binary threshold defines success?
> - What scope boundaries matter?
> - What should cause the agent to stop and ask?
file: `skills/.curated/define-goal/SKILL.md`
>    - Reject pure activity goals such as "make progress," "keep investigating," "improve things," or "work on X" unless they are sharpened into a verifiable outcome.

### 6. instance: A CI-fixing skill gathers failure context and drafts a plan, but implements only after explicit user approval and treats non-GitHub CI providers as out of scope. (unmeasured)
file: `skills/.curated/gh-fix-ci/SKILL.md`
> description: "Use when a user asks to debug or fix failing GitHub PR checks that run in GitHub Actions; use `gh` to inspect checks and logs, summarize failure context, draft a fix plan, and implement only after explicit approval. Treat external providers (for example Buildkite) as out of scope and report only the details URL."
