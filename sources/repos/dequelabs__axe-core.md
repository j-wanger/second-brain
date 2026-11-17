---
repo: dequelabs__axe-core
url: https://github.com/dequelabs/axe-core
commit: 73b05b710a39693bbe8c0db57479f20ab50db486
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, doc/examples/pr-review-patterns.md, .github/review.yml]
---
An accessibility-testing engine for web pages (rules and checks run against the DOM). Its only agent-facing material is a single context file for coding agents plus copy-paste reference docs it points to.

## Items

### 1. instance: one tool-neutral agent context file (AGENTS.md); the Claude-specific CLAUDE.md only imports it (unmeasured)
file: `CLAUDE.md`
> @AGENTS.md
file: `AGENTS.md`
> # axe-core — Claude Code Context
>
> **Last updated:** 2026-03-19

### 2. instance: agent context file lists the reviewers' most-rejected mistakes as hard rules and points to a doc of mined PR-review feedback (unmeasured)
file: `AGENTS.md`
> - **Never** import `commons` from `core/utils`. This is the most commonly rejected violation.
file: `AGENTS.md`
> - **PR review patterns:** `doc/examples/pr-review-patterns.md` — common reviewer feedback, anti-patterns, what reviewers look for
file: `doc/examples/pr-review-patterns.md`
> Common feedback and anti-patterns observed in axe-core code reviews.
