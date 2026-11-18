---
type: feature
name: "nana-setup installs the Claude Code half and doctor judges the machine"
project: nana-pi
status: built
implemented_in: ["packages/nana-setup/bin/nana-setup.mjs", "packages/nana-setup/lib/steps.mjs", "packages/nana-setup/lib/doctor.mjs", "packages/nana-setup/lib/hook-health.mjs", "packages/nana-setup/bin/install-check.mjs", "packages/nana-setup/lib/pi-pin.mjs", "packages/nana-setup/lib/retired.mjs"]
governed_by:
  - {concept: check-agent-config-in-code, status: met, how: "doctor and the session-start stale-copy producer judge hook links and settings.json wiring in code and print a check or cross per surface.", check: "packages/nana-setup/tests/stale-copies.test.mjs"}
  - {concept: govern-agent-config-like-ci, status: met, how: "Canonical hooks, rules and skills live in the repository and are symlinked into ~/.claude, so every change to them goes through a reviewed lane.", check: "packages/nana-setup/tests/install.test.mjs"}
  - {concept: pin-installed-agent-tooling, status: partial, how: "Install hints pin pi to CI's version with an npm --before cutoff and doctor flags a mixed install, but the supported range spans pi 1.0.3 to 1.4.0 and install scripts are not turned off.", check: "packages/nana-setup/tests/pi-install-pin.test.mjs"}
  - {concept: selective-repair, status: met, how: "Setup retires only legacy artifacts whose exact captured file fingerprints match, so a user-edited file is left in place.", check: "packages/nana-setup/tests/retired-artifacts.test.mjs"}
  - {concept: guard-survives-runtime-change, status: partial, how: "Windows hooks run from the checkout with a Claude Code version floor and win32 degrade tests, but Linux has no recorded machine install.", check: "packages/nana-setup/tests/win32-degrade.test.mjs"}
  - {concept: run-each-runtime-through-one-scripted-session, status: partial, how: "install-check rehearses install, hooks and a builder and review turn in an isolated home on macOS and Windows, but not one script compared step by step across pi and Claude Code.", check: "packages/nana-setup/tests/install-check.test.mjs"}
---
nana-setup installs the Claude Code hooks, rules, skills, settings wiring and user-scope pi config; doctor prints a machine check list, and install-check rehearses install and hooks in an isolated home.

## Gaps
- pin-installed-agent-tooling: a range of pi versions is supported rather than one pinned version.
- guard-survives-runtime-change: Linux runs only in hosted CI.
- run-each-runtime-through-one-scripted-session: no shared scripted session compares the two runtimes.

## History
- 2026-11-18: created from the nana-pi capability model
