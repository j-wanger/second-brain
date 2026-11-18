---
name: An off hook cut summary forks to zero while a pass hook changed nothing
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
In one ~2.5-min agent run per harness version from 2.1.301 to 2.1.317, summary forks counted 5 with no hook, 5 with the hook loaded but passive, and 0 with it off.

## Sources
- sources/repos/gist__flamerix.md: one run per version, model haiku, headless with an opt-in env var; some rows 5 / 6 / 0 from timing; versions 2.1.257 and 2.1.280 gave 1 / 1 / 0

## History
- 2026-11-17 b128: created from the repo study of the agent_summary gist
- 2026-11-17 f-b128: also attached evidence+ to ablation-ladder (verifier b128, log 17735): it is the measured result of the loaded-but-inert-control-arm technique attached there; the 5/5/0 numbers moved here off that technique's statement
