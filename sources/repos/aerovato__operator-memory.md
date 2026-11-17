---
repo: aerovato__operator-memory
url: https://github.com/aerovato/operator-memory
commit: c535a558e16612ac82040360b00bb4a87ba108ee
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/comparison.md, .operator-shared/specs/preamble.md, packages/core/src/preamble.ts, packages/core/src/prompts/preamble.ts, packages/core/src/memory/frontmatter.ts, packages/opencode-v2/src/preamble.ts, packages/opencode-v2/src/index.ts, packages/claude-code/src/register.ts, packages/claude-code/hooks/hooks.json, packages/helper/src/lint.ts]
---
A memory plugin for coding-agent harnesses (Claude Code, Codex, OpenCode, Pi and others) that replaces retrieved memory snippets with an agent-maintained Markdown "brain" (instructions, catalogs, code indexes, specs) injected as a deterministic session preamble.

## Items

### 1. idea: Agent memory should be maintained documentation updated at its canonical source, not captured snippets retrieved by similarity, which surfaces an obsolete decision next to its replacement with nothing marking which is current
file: `docs/comparison.md`
> - **Memories are surfaced by similarity.** Similarity search ranks how close two snippets are in embedding space. That's it. An obsolete decision and its replacement rank side by side; the model gets both and guesses. Nothing in the system knows which is current.
file: `docs/comparison.md`
> - **Agents can't search for what they don't know.** A search tool requires the agent to recognize missing context and phrase a query that surfaces it. The agent doesn't know what it doesn't know.
file: `README.md`
> When project truth changes, the agent updates the canonical file instead of adding a RAG database record. For more details, see [Architecture](docs/architecture.md).

### 2. technique: A deterministic session preamble loads only guidance, partition instructions (least to most authoritative, so later wins), catalogs and the main code index; all other documents stay on disk, routed by catalog entries with a "Read If" condition
file: `packages/core/src/preamble.ts`
>     : `<operator-instructions>
> Operator instruction contents from least to most authoritative:
file: `packages/core/src/prompts/preamble.ts`
> - Use the catalog as an intelligent listing of your brain contents.
> - File bodies are not auto-attached. **Read cataloged files when their Read If matches the task.**
file: `docs/architecture.md`
> Everything else — specifications, plans, research, guides — stays on disk and is read deliberately when the task calls for it. Loading is deterministic: the same session start produces the same orientation, every time.

### 3. technique: Code index files must carry `description` and `read_if` frontmatter; the preamble lists every index path with those two fields but injects only the main index body, and flags invalid frontmatter for the agent to repair
file: `packages/core/src/preamble.ts`
>       lines.push(`${indent}Description: ${index.frontmatter.value.description}`);
>       lines.push(`${indent}Read If: ${index.frontmatter.value.readIf}`);
file: `packages/core/src/preamble.ts`
>         `${indent}Error: Invalid frontmatter. Action: Open ${root}/index/${index.path} and fix its description and read_if frontmatter.`,
file: `packages/core/src/memory/frontmatter.ts`
>         message: "Frontmatter requires string description and read_if fields",

### 4. technique: The preamble is rendered once per session and cached by session ID so the prompt prefix stays cacheable; brain edits during the session do not re-render it, and the next session loads the updated snapshot
file: `packages/opencode-v2/src/preamble.ts`
>   const cached = options.cache.get(options.sessionID);
>   if (cached !== undefined) return cached;
file: `.operator-shared/specs/preamble.md`
> The preamble gives the agent fixed Operator guidance and available durable Memory. Prefer a synthetic model-call contribution rendered once and held immutable for the session so its prefix remains cacheable.

### 5. technique: Fixed "core tenets" are placed after all memory files and before warnings, so the behavioral reminders sit closest to the first user turn
file: `packages/core/src/preamble.ts`
>   sections.push(PREAMBLE_TENETS);
>   for (const warning of warnings) {
>     sections.push(warning);
>   }
file: `.operator-shared/specs/preamble.md`
> Core tenets are fixed text injected after memory files and before warnings so they sit closer to the first user turn.

### 6. technique: If any memory partition fails to load, no memory is injected at all; a diagnostic replaces it, tells the agent to repair only reported failures without deleting content, and to ask the user for a fresh session rather than resume the task
file: `packages/core/src/preamble.ts`
>   if (!memory.shared.ok || !memory.user.ok || !memory.private.ok) {
>     return {
>       content: `${PREAMBLE_PROMPT}\n\n${renderLoadDiagnostic(memory)}`,
>       loaded: false,
>     };
>   }
file: `packages/core/src/preamble.ts`
> - When validation succeeds, tell the user that loading is repaired and ask them to start a new session and resubmit their original request so the complete preamble is loaded. Do not resume the original task in this diagnostic-only session.

### 7. technique: Spawned sub-agents receive the same memory preamble prepended to their prompt, not just the main session
file: `packages/claude-code/src/register.ts`
>   on("agent.spawn", async ($, event, next) => {
>     const text = await render($);
>     return next(text === null ? event : { ...event, prompt: text + event.prompt });
>   });

### 8. instance: Agent-written memory is restricted to what the code cannot show (contracts, invariants, decisions); no restating implementation, and changed truth is rewritten in place in the present tense rather than appended (unmeasured)
file: `packages/core/src/prompts/preamble.ts`
> As you work, record only what future sessions will need. **Do not document anything already evident from the code.** The brain holds big-picture contracts, analysis, meta-requirements, invariants, conventions, standards and more. Do not restate implementation or inventory artifacts the code already contains. Don't bloat documents with minor tweaks.
file: `packages/core/src/prompts/preamble.ts`
> - **Proactively update your brain.** When durable truth changes, rewrite its canonical home in the present tense (specs, knowledge, plans → delete/convert when done, product vision). No edit sprawl. Update naturally; state what is true now.
