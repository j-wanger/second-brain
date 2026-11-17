---
repo: trailofbits__mewt
url: https://github.com/trailofbits/mewt
commit: e96e71969ae9b9d3ef7562ae5a3a60de6050c0d0
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, skills/add-language-support/SKILL.md, tests/languages.rs]
---
A Rust mutation-testing tool (tree-sitter based, multi-language); its only agent angle is the coding-agent guidance it ships for contributors: an always-applied AGENTS.md/CLAUDE.md and one skill for adding a language, symlinked into both .claude/skills and .agents/skills.

## Items

### 1. instance: A contributor skill is written as a linear sequence of phases, each with entry and exit criteria, and forbids moving on until a phase's validation passes (unmeasured).
file: `skills/add-language-support/SKILL.md`
> **Verification Required**: Each phase has explicit exit criteria. Do not proceed to the next phase until all validation passes.
file: `skills/add-language-support/SKILL.md`
> **Entry Criteria**: User has requested language support

### 2. technique: A convention the agent skill states (one test module per mutation slug) is enforced by a guard test that fails on any slug without a test file, so the rule does not depend on the agent following prose.
file: `skills/add-language-support/SKILL.md`
> **Per-Slug Mutation Tests**: Every mutation slug exposed by the engine must have a dedicated test module under `tests/<language>/mutations/<SLUG>.rs`. The guard test in `tests/languages.rs` enforces this convention. New languages must be wired into the guard before landing.
file: `tests/languages.rs`
>     assert!(
>         missing.is_empty(),
>         "{language_name} is missing mutation test modules for slugs: {missing:?}"
>     );

### 3. instance: The always-applied agent guidelines open with epistemic rules (state assumptions before coding, do not claim unverified correctness, handle more than the happy path) and require user confirmation before schema changes or deleting todo files (unmeasured).
file: `AGENTS.md`
> - Do not write code before stating assumptions.
> - Do not claim correctness you haven't verified.
> - Do not handle only the happy path.
> - Under what conditions does this work?
file: `AGENTS.md`
> - If migrations required, ask user for confirmation first
