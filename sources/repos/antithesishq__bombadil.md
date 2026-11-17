---
repo: antithesishq__bombadil
url: https://github.com/antithesishq/bombadil
commit: 832faf4d953e2c56d1d901aca1bb2c3c3170221d
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/development/gen-ai-policy.md, docs/manual/src/01-introduction.md, examples/claude.ts, .github/pull_request_template.md]
---
Bombadil is a property-based testing (fuzzing) tool for web and terminal UIs: a spec in TypeScript exports properties and weighted action generators, and the runner loops extract state, check properties, pick an action, wait for the next event.

## Items

### 1. technique: Fuzzing a coding-agent TUI: a state extractor detects the agent's "working" indicator and the action generator weights a no-op at 1000 (versus 10) while it works, otherwise hammering random text, control sequences, submits, scrolls and resizes.
file: `examples/claude.ts`
> /// This is a spec for Claude Code, the TUI coding agent from Anthropic.
file: `examples/claude.ts`
>     // Noop, most likely when Claude says it's working, to give it a chance to
>     // finish. We do still allow for input, which usually means queued messages.
>     [ui.current?.working ? 1000 : 10, typeFromSet(CharSet.fromLiterals(""))],

### 2. instance: Property-based exploration is pitched as the answer to brittle example tests written by coding agents, which only cover the cases someone thought of. (unmeasured)
file: `docs/manual/src/01-introduction.md`
> * Costly, because maintaining suites of Playwright or Cypress tests takes a lot
>   of work. Even in the age of AI, tests written and updated by coding agents
>   can easily break and require your attention.
file: `docs/manual/src/01-introduction.md`
>   cases that are important. But what about everything else --- like all the
>   stuff you or the agent didn't think about testing?

### 3. instance: A contribution policy for AI use: generated code is allowed if reviewed and disclosed, but docs, comments and human communication must be human-written, with any LLM output fenced in a details block. (unmeasured)
file: `docs/development/gen-ai-policy.md`
> Generative AI is allowed in the context of coding, if thoroughly reviewed by the responsible author first, and if clearly stated when submitted for review by others, in case there's a substantial amount. If you've written (or rewritten) most of it the provenance disclaimer is optional.
file: `docs/development/gen-ai-policy.md`
> Similar to documentation, using LLMs to generate communication is not allowed, including GitHub issues, pull request descriptions, Discord messages, and other human-to-human communication within the project. If you embed snippets of generated text in otherwise human-written text, put it in a `details` block:
file: `.github/pull_request_template.md`
> If you use an LLM to produce substantial amounts of the code itself, include a
> note at the top of the PR:
