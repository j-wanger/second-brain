---
repo: Factory-AI__eslint-plugin
url: https://github.com/Factory-AI/eslint-plugin
commit: e713ca4f0376c4389a80a8dff23da368a487e8f5
studied: 2026-11-16
files_read: [README.md, rules/require-test-files/index.js, rules/require-v0-strict-schemas/index.js, rules/filename-match-export/index.js, rules/structured-logging/README.md]
---
An ESLint plugin of custom rules (file organization, naming, testing, logging, routes, React) published as an example of how an agent-first organization uses lint rules to steer coding agents.

## Items

### 1. instance: Codebase conventions are encoded as custom lint rules so agents get deterministic feedback, with per-rule markdown written for agents to adapt to other stacks (unmeasured)
file: `README.md`
> An open-source ESLint plugin showcasing how agent-native organizations use custom lint rules to drive AI coding agents toward better results.
file: `README.md`
> We have included comprehensive markdown documentation for each rule (in `rules/<rule-name>/README.md`) that makes it easy for any AI agent to parse and adapt to your custom tech stack or framework.

### 2. technique: Lint rule messages name the exact fix to apply, not just the violation, so the error text doubles as the agent's next instruction
file: `rules/require-v0-strict-schemas/index.js`
> 'v0 API schemas must use .strict() on z.object() to reject unknown properties. Add .strict() after the object definition.',
file: `rules/filename-match-export/index.js`
> 'Filename "{{filename}}" should match the exported {{exportType}} name "{{exportedName}}". Expected "{{expectedFilename}}".',
