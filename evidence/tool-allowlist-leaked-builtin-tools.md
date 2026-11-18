---
name: A tool allowlist still left built-in platform tools exposed
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
In trial runs of one scheduled agent factory, agents could still reach built-in repository-host tools outside their configured tool allowlist, so the setup inspects the effective tools and denies out-of-role ones explicitly.

## Sources
- sources/repos/mikolalysenko__instant-factory.md: BOOTSTRAP.md; observed in trial runs, no counts given

## History
- 2026-11-18 b142: created from the instant-factory repo
