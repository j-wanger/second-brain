---
type: feature
name: "Copier templates scaffold or adopt projects and ship gated version tags"
project: nana-pi
status: built
implemented_in: ["copier.yml", "templates/_shared", "templates/python", "templates/typescript", "scripts/template-acceptance.mjs", "scripts/template-release.mjs", "packages/nana-pack/skills/adopt-structure"]
governed_by:
  - {concept: keep-agent-operated-processes-as-code, status: met, how: "Generated projects carry CI config, the requirements rail, the map script, nested AGENTS.md and the frontier seeds as files the agent can read and change.", check: "packages/nana-pack/tests/templates-render.test.mjs"}
  - {concept: fix-the-class-at-a-shared-point, status: met, how: "templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project.", check: "packages/nana-pack/tests/templates-working.test.mjs"}
  - {concept: keep-loaded-context-small, status: met, how: "Templates emit a lean root AGENTS.md with per-folder AGENTS.md, and start-file character budgets are checked.", check: "packages/nana-pack/tests/templates-working.test.mjs"}
  - {concept: pass-on-one-platform-not-another, status: met, how: "Release acceptance renders both templates and adoption modes at one commit and runs each through its native toolchain, on macOS and Windows.", check: "packages/nana-pack/tests/template-acceptance.test.mjs"}
  - {concept: guard-the-boundary-out-of-reach, status: partial, how: "Tags are cut by npm run release, which runs acceptance first, and CI releases only after green suite and install checks, but a hand-made tag is not refused.", check: "packages/nana-pack/tests/template-release.test.mjs"}
---
The repo root is a copier source: scaffold skills generate projects, adopt skills retrofit configs or the navigation layer, and generated CI goes red when a newer template tag exists.

## Gaps
- guard-the-boundary-out-of-reach: release gating lives in the release script and CI, not on tag creation.

## History
- 2026-11-18: created from the nana-pi capability model
- 2026-11-22 r: re-checked after consolidation moved this verdict to keep-loaded-context-small, and against counter-evidence small-index-runs-created-more-ideas: the start-file budgets are checked in code, which is what the idea asks; back to met as before consolidation
