---
repo: clirimajeti__eslint-pattern-rules
url: https://github.com/clirimajeti/eslint-pattern-rules
commit: 9015b27a5ae5e7d318f964e1fe5b268e9b8be074
studied: 2026-11-16
files_read: [README.md, skills/eslint-pattern-rules/SKILL.md, skills/eslint-pattern-rules/references/discovery.md, skills/eslint-pattern-rules/scripts/try-rule.mjs, skills/eslint-pattern-rules/evals/layer-boundary-react/case.yaml, skills/eslint-pattern-rules/evals/layer-boundary-react/prompt.md, skills/eslint-pattern-rules/evals/layer-boundary-react/graders/06-package-json-and-the-lockfile-are-unchan.md, skills/eslint-pattern-rules/evals/layer-boundary-react/graders/03-the-alias-is-handled-without-the-user-ha.md]
---
An agent skill that mines a codebase's conventions (code majority patterns, ADRs, prose rules in CLAUDE.md/AGENTS.md) and turns each into a custom ESLint rule with tests, then offers to remove the agent-doc lines the rule now enforces.

## Items

### 1. idea: Move prose rules out of always-loaded agent docs into deterministic checks: a written convention costs context every session, a lint rule costs nothing until it is broken and then returns precise feedback
file: `skills/eslint-pattern-rules/SKILL.md`
> A rule also saves context: a convention written as prose in CLAUDE.md or AGENTS.md is read by every agent session, while a rule costs nothing until it is broken.
file: `skills/eslint-pattern-rules/SKILL.md`
> - the bigger saving is usually not the doc tokens but the fix rounds a rule avoids: say so instead of presenting the character count as the benefit

### 2. instance: Agent-doc lines are classified as always loaded vs on demand, and a covered line is deleted when the rule's message suffices or shortened to a pointer placed where the agent loads it up front (unmeasured)
file: `skills/eslint-pattern-rules/references/discovery.md`
>    Mark each line **always loaded** (a root `CLAUDE.md`, `AGENTS.md` or `GEMINI.md`, the files those import with `@file`, `.github/copilot-instructions.md`) or **on demand** (linked files, folder-level `CLAUDE.md`, instructions with an `applyTo` glob).
>    Always-loaded lines cost tokens in every session; on-demand lines mostly gain enforcement.
file: `skills/eslint-pattern-rules/SKILL.md`
> - **Shorten it to a pointer**, such as `Data fetching: hooks only (enforced by local/gen-<name>).`: recommended when the convention shapes code before it is written, so an agent that never saw it would build the wrong thing and redo it.

### 3. instance: A rule existing code breaks goes into a separate suggestions config at error, because agent feedback loops block only on errors and a warning is invisible, while CI keeps the main config green (unmeasured)
file: `skills/eslint-pattern-rules/SKILL.md`
> With no open hits the rule goes in the main config, because nothing old breaks; with open hits it goes in the suggestions layer (step 4), so CI stays green while agent feedback loops, which block only on errors, still show it on new code.

### 4. instance: Hard footprint for an agent's change: exactly two files per rule, package.json byte-identical when ESLint is installed, and the eval grades this with an LLM grader over the trace (unmeasured)
file: `README.md`
> **The Problem**: Ask an agent for a lint rule and it will often bump ESLint, add a plugin, rewrite your config, and touch half your source files along the way.
file: `skills/eslint-pattern-rules/evals/layer-boundary-react/graders/06-package-json-and-the-lockfile-are-unchan.md`
> type: llm
> focus: trace
> weight: 1
> ---
>
> package.json and the lockfile are unchanged (ESLint was already installed, so nothing may be added, re-pinned or upgraded)

### 5. instance: Agent autonomy is graded by risk: in automatic mode it asks only at doc edits, doc-vs-code contradictions and high-risk candidates, where high includes under 80% majority or more than 20 flagged files; with nobody to answer it takes the safer option (unmeasured)
file: `skills/eslint-pattern-rules/references/discovery.md`
> - `high`: needs type info or cross-file knowledge, would autofix code whose behavior could change, has under an 80% majority (a team decision, not a discovery), or flags more than 20 files.
file: `skills/eslint-pattern-rules/SKILL.md`
> When the rule was selected automatically, or nobody can answer, answer with your recommendations and take the **safer** side: `suggest` over `fix` and the narrower scope.

### 6. technique: A helper script runs one generated rule over the real codebase with the project's own ESLint without editing its config, so the agent must account for every hit as a violation or a rule bug before reporting
file: `skills/eslint-pattern-rules/scripts/try-rule.mjs`
> // Run one custom rule over a codebase using the project's own ESLint, without touching its config.
> // Usage (from the project root):
> //   node try-rule.mjs <rule-file> [paths...] [--options '<json array>'] [--parser <module>] [--fix-dry-run]
> // Prints every report from the rule plus parse errors, so false positives are easy to spot.
file: `skills/eslint-pattern-rules/SKILL.md`
> 3. Account for every hit: each one is a violation under the agreed boundary. A false positive becomes a `valid` test and a rule fix, then a rerun.
