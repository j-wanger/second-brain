---
repo: jsdom__jsdom
url: https://github.com/jsdom/jsdom
commit: 9f2e49a78663b686bc70e639563d52916d4f5c71
studied: 2026-11-16
files_read: [AGENTS.md, CLAUDE.md, Contributing.md, .agents/skills/wpt-roll/SKILL.md]
---
jsdom is a JavaScript implementation of web standards for Node.js; it is not agent software, but its agent instructions (AGENTS.md, with CLAUDE.md a symlink to it) and a WPT-roll skill record how maintainers steer coding agents on a repo with slow test suites.

## Items

### 1. instance: Agent instructions name a recurring agent mistake (piping test output through tail and rerunning) and prescribe compact output instead: a minimal reporter, single-test runs unpiped, and suite output written to a temp file (unmeasured).
file: `AGENTS.md`
> **CRITICAL: Never pipe test output through `| head`, `| tail`, or `| grep`.** You repeatedly make this mistake, truncating test output and losing critical information. This wastes expensive WPT test runs.
file: `AGENTS.md`
> **Always pass `--reporter min`** when running tests. The default reporter prints every passing test name, which wastes context window space. The `min` reporter prints only a one-line summary for passing runs, while still showing full details (test name, error message, stack trace) for any failures.

### 2. instance: Agent skill warns that a passing count is not evidence of behavior: Mocha's passing count includes expected-failure wrappers, and results must be tied to the exact configuration tested (unmeasured).
file: `.agents/skills/wpt-roll/SKILL.md`
> Mocha's passing count includes successful expected-failure wrappers. It is not the number of WPT files that pass outright or the number of protected assertions. Tie reported results to the exact configuration tested; earlier successful runs do not validate a later expectation rewrite.

### 3. instance: Agent contribution policy: never invent test results or citations, escalate to the human when the environment prevents required tests, and write a failing test first or escalate if none can be made to fail (unmeasured).
file: `AGENTS.md`
> - Run the relevant web platform tests. If hosts file access prevents this, stop and ask the human contributor to run them before opening a pull request.
> - Never invent motivations, test results, specification support, or citations.
file: `AGENTS.md`
> When investigating issues raised by the user, try to write a failing test first, before changing any code. If you can't get a test to fail, then escalate to the user for discussion before proceeding.
