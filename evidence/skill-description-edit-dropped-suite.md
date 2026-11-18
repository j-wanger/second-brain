---
name: One skill-description rewrite silently dropped an instruction suite to 0.56
kind: finding
attached_to:
  - {to: recheck-instructions-on-every-release, as: evidence+}
---
A deliberately careless rewrite of one skill's trigger description dropped an instruction eval suite from 1.00 to 0.56: the skill was discovered but never invoked. A repair re-run went green for $0.28 of a $2.00 budget.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: README and docs/example-break/repair-summary.md; injected break; verification re-ran 2 of 4 failing cases with 2 runs each

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
