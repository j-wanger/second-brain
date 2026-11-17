---
repo: mskelton__eslint-plugin-playwright
url: https://github.com/mskelton/eslint-plugin-playwright
commit: d499b63fbd0572f4980cf180866b75483f63ebd1
studied: 2026-11-16
files_read: [README.md, CONTRIBUTING.md, .claude/skills/create-rule/SKILL.md, docs/rules/no-wait-for-timeout.md]
---
An ESLint plugin with lint rules for Playwright test code. Its only agent-facing content is one repo-local Claude skill for adding a new rule.

## Items

### 1. instance: a repo-local agent skill encodes the full multi-file checklist (rule, test, registry, docs, README row) for a recurring change and ends with a test command to verify (unmeasured)
file: `.claude/skills/create-rule/SKILL.md`
> description: Create a new ESLint rule for eslint-plugin-playwright. Use when asked to implement a new rule, add a rule, or create a lint rule for this plugin.
file: `.claude/skills/create-rule/SKILL.md`
> ## Verify
>
> Run tests to confirm everything works:
>
> ```bash
> yarn test <rule-name>
> ```
