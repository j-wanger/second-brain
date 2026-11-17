---
repo: kaihowl__git-perf
url: https://github.com/kaihowl/git-perf
commit: d77ddfd39b5417fd196fe614bc8dc0c4774a67ed
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, evaluation/INDEX.md, .cargo/mutants.toml, .github/workflows/pr-mutation-testing.yml]
---
A Rust CLI that stores performance measurements in git notes and audits them statistically for regressions. Its only agent angle is how it gates AI-agent pull requests.

## Items

### 1. technique: Coding agents must pass mutation testing scoped to the PR diff; CI runs cargo-mutants --in-diff and fails the PR when any mutant in changed code survives.
file: `AGENTS.md`
> **MANDATORY for AI Agents**:
> - Always explicitly specify the PR title using Conventional Commits format
> - Never rely on auto-generated titles - they break CI
> - Title must be provided when creating pull requests
> - **CRITICAL**: Check for missed mutants before creating PR (see [Mutation Testing](#mutation-testing-required-before-pr))
file: `.github/workflows/pr-mutation-testing.yml`
>         # Run cargo-mutants with --in-diff to test only changed code
>         # Exit codes: 0=all mutants caught, 2=missed mutants, 3=timeouts, others=errors
>         # For PR validation, we want to FAIL on missed mutants (strict mode)
file: `AGENTS.md`
> **If mutants missed**: Check `mutants.out/` for which code paths need tests (boundary conditions, error handling, boolean branches, edge cases).
