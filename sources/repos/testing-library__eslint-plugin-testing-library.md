---
repo: testing-library__eslint-plugin-testing-library
url: https://github.com/testing-library/eslint-plugin-testing-library
commit: 6f5c603a1799faece496a8ba85806894144c18b8
studied: 2026-11-16
files_read: [.github/copilot-instructions.md]
---
An ESLint plugin of lint rules for Testing Library tests; nothing in its code concerns agents, and its only agent-relevant content is the repository instruction file for GitHub Copilot.

## Items

### 1. instance: a coding-agent onboarding file lists each validation command with its expected run time and tells the agent to trust the file and search the repo only when it falls short, to cut exploration (unmeasured)
file: `.github/copilot-instructions.md`
> | `pnpm run test`             | Run all tests            | ~40s | Thousands of tests            |
file: `.github/copilot-instructions.md`
> These instructions have been tested and verified. Only search for additional information if:
> 
> 1. These instructions are incomplete for your specific task
> 2. You encounter an error not covered here
> 3. You need details about a specific rule's implementation
