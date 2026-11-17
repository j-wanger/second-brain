---
repo: openai__skills
url: https://github.com/openai/skills
commit: 49f948faa9258a0c61caceaf225e179651397431
studied: 2026-11-16
files_read: [README.md, contributing.md, skills/.system/skill-creator/SKILL.md, skills/.system/skill-creator/scripts/quick_validate.py, skills/.curated/define-goal/SKILL.md, skills/.curated/gh-fix-ci/SKILL.md, skills/.curated/cli-creator/SKILL.md, skills/.curated/cli-creator/references/agent-cli-patterns.md, skills/.system/openai-docs/SKILL.md, skills/.system/openai-docs/references/prompting-guide.md, skills/.system/openai-docs/scripts/fetch-codex-manual.mjs, skills/.curated/migrate-to-codex/references/differences.md, skills/.curated/migrate-to-codex/scripts/migrate/instructions.py, skills/.curated/migrate-to-codex/scripts/migrate/skills.py, skills/.curated/migrate-to-codex/scripts/migrate/common.py, skills/.curated/security-threat-model/SKILL.md, skills/.curated/security-threat-model/references/prompt-template.md, skills/.system/skill-creator/references/openai_yaml.md, skills/.curated/gh-address-comments/SKILL.md, skills/.curated/playwright-interactive/SKILL.md]
deepened: 2026-11-16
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

### 7. idea: A CLI built for an agent should expose composable discover, resolve, read and context primitives, resolve human input to stable IDs so the agent stops re-searching, and keep JSON on stdout with diagnostics on stderr.
file: `skills/.curated/cli-creator/references/agent-cli-patterns.md`
> Good CLIs for Codex expose composable primitives. Avoid a single command that tries to "do the whole investigation" when smaller discover, read, resolve, download, inspect, draft, and upload commands would compose better.
file: `skills/.curated/cli-creator/references/agent-cli-patterns.md`
> Do not force Codex to repeatedly search when it already has a stable ID.
file: `skills/.curated/cli-creator/references/agent-cli-patterns.md`
> - Emit JSON to stdout only.
> - Send progress and diagnostics to stderr.
file: `skills/.curated/cli-creator/references/agent-cli-patterns.md`
> Start shallow by default. Add explicit knobs for breadth:

### 8. idea: Agent-facing write commands should each do one named action, offer dry-run or draft first, and never hide writes inside broad commands like fix or debug.
file: `skills/.curated/cli-creator/SKILL.md`
> - Write commands do one named action each: create, update, delete, upload, schedule, retry, comment, draft. They accept the narrowest stable resource ID, support `--dry-run`, `draft`, or `preview` first when the service allows it, and do not hide writes inside broad commands such as `fix`, `debug`, or `auto`.

### 9. idea: For log tools, keep deterministic snippet extraction (files, line ranges, matched rules, short excerpts) separate from model interpretation.
file: `skills/.curated/cli-creator/SKILL.md`
> For log-oriented CLIs, keep deterministic snippet extraction separate from model interpretation. Prefer a command that emits filenames, line numbers or byte ranges, matched rules, and short excerpts.

### 10. instance: A tool's companion skill is kept smaller than the tool's README and written in the order an agent should use the tool, not as a feature tour. (unmeasured)
file: `skills/.curated/cli-creator/references/agent-cli-patterns.md`
> The companion skill should be smaller than the CLI README. It should teach the path through the tool:
file: `skills/.curated/cli-creator/SKILL.md`
> Write the companion skill in the order a future Codex thread should use the CLI, not as a tour of every feature. Explain:

### 11. idea: For stronger models, prompt the outcome, success criteria and constraints rather than every step; reserve ALWAYS/NEVER for true invariants and use decision rules for judgment calls.
file: `skills/.system/openai-docs/references/prompting-guide.md`
> Avoid carrying over every instruction from an older prompt stack. Legacy prompts often over-specify the process because earlier models needed more help staying on track. With GPT-5.5, that can add noise, narrow the model's search space, or lead to overly mechanical answers.
file: `skills/.system/openai-docs/references/prompting-guide.md`
> **Avoid unnecessary absolute rules.** Older prompts often use strict instructions like `ALWAYS`, `NEVER`, `must`, and `only` to control model behavior. Use those words for true invariants, such as safety rules, required output fields, or actions that should never happen. For judgment calls, such as when to search, ask for clarification, use a tool, or keep iterating, prefer decision rules instead.

### 12. idea: Give retrieval an explicit budget: a stopping rule listing when another search is justified, and forbidding searches only to polish wording or cite nonessential details.
file: `skills/.system/openai-docs/references/prompting-guide.md`
> Retrieval budgets are stopping rules for search. They tell the model when enough evidence is enough.
file: `skills/.system/openai-docs/references/prompting-guide.md`
> Do not search again to improve phrasing, add examples, cite nonessential details, or support wording that can safely be made more generic.

### 13. technique: Migrating agent config between harnesses, a neutral instruction file is symlinked to AGENTS.md to keep one body, harness-specific markers force a copy for manual rewrite, and AGENTS.md files over 32KB get a warning.
file: `skills/.curated/migrate-to-codex/scripts/migrate/instructions.py`
> def should_symlink_instructions(content: str) -> bool:
>     return not any(marker in content for marker in CLAUDE_ONLY_INSTRUCTION_MARKERS)
file: `skills/.curated/migrate-to-codex/scripts/migrate/instructions.py`
> MAX_AGENTS_MD_BYTES = 32 * 1024

### 14. technique: When a source tool allowlist has no enforceable equivalent, the migrator keeps it only as prompt text, labels it as not a permission boundary, and wraps it in a MANUAL MIGRATION REQUIRED block.
file: `skills/.curated/migrate-to-codex/scripts/migrate/skills.py`
>             "Claude `allowed-tools` was preserved as prompt guidance, not a Codex permission boundary.\n\n"
file: `skills/.curated/migrate-to-codex/scripts/migrate/common.py`
>     return "## MANUAL MIGRATION REQUIRED\n\n" + "\n\n".join(
file: `skills/.curated/migrate-to-codex/references/differences.md`
> | Independent agent permissions | Parent sandbox inheritance + runtime overrides | Behavior change | Codex custom-agent files set defaults, not hard isolation from the parent turn. |

### 15. technique: A docs helper builds an outline mapping each level-2/3 heading of a large manual to its line range, so the agent reads only the needed section.
file: `skills/.system/openai-docs/scripts/fetch-codex-manual.mjs`
>     if (level < 2 || level > 3) return;
file: `skills/.system/openai-docs/scripts/fetch-codex-manual.mjs`
>         return `${indent}- ${heading.title} (lines ${heading.startLine}-${heading.endLine})`;

### 16. instance: A threat-modeling skill requires an evidence anchor (repo path) for every architectural claim, downgrades severity when attacker control is unlikely, and pauses for the user to confirm assumptions before the final report. (unmeasured)
file: `skills/.curated/security-threat-model/references/prompt-template.md`
> - Every architectural claim must be backed by at least one "Evidence anchor" referencing a repo path
file: `skills/.curated/security-threat-model/references/prompt-template.md`
> - If a vulnerability class requires attacker control that likely does not exist for this repo's real usage, say so and downgrade severity.
file: `skills/.curated/security-threat-model/SKILL.md`
> - Pause and wait for user feedback before producing the final report.

### 17. instance: Skill UI and dependency metadata lives in a separate file meant for the harness, not the agent, keeping it out of the skill body. (unmeasured)
file: `skills/.system/skill-creator/references/openai_yaml.md`
> `agents/openai.yaml` is an extended, product-specific config intended for the machine/harness to read, not the agent. Other product-specific config can also live in the `agents/` folder.

### 18. instance: Before signing off UI work, the agent builds a QA inventory from requirements, implemented behavior and its planned final claims, maps each to a check, and adds at least 2 off-happy-path scenarios. (unmeasured)
file: `skills/.curated/playwright-interactive/SKILL.md`
>    - Anything that appears in any of those three sources must map to at least one QA check before signoff.
file: `skills/.curated/playwright-interactive/SKILL.md`
>    - Add at least 2 exploratory or off-happy-path scenarios that could expose fragile behavior.

### 19. idea: Normalize screenshots sent to a model to CSS pixels: returned coordinates then line up with click targets, and image tokens drop.
file: `skills/.curated/playwright-interactive/SKILL.md`
> If you will emit a screenshot with `codex.emitImage(...)` for model interpretation, normalize it to CSS pixels for the exact region you captured before emitting. This keeps returned coordinates aligned with Playwright CSS pixels if the reply is later used for clicking, and it also reduces image payload size and model token cost.
