---
repo: Fission-AI__OpenSpec
url: https://github.com/Fission-AI/OpenSpec
commit: 2bd5bc3be964404657439f538857fcdf550f7398
studied: 2026-11-16
files_read: [README.md, docs/agent-contract.md, docs/how-commands-work.md, docs-lab/reference/architecture/design-decisions.md, skills/openspec-verify-change/SKILL.md, src/core/artifact-graph/state.ts, src/core/artifact-graph/graph.ts, src/core/artifact-graph/instruction-loader.ts, src/core/project-config.ts, src/core/references.ts, src/core/templates/workflows/apply-change.ts, schemas/spec-driven/schema.yaml]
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
