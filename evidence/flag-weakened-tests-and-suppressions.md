---
name: Flag diffs that weaken tests or add suppressions
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Deterministically flag a diff that removes, skips or focuses tests, lowers coverage thresholds, or adds ignore comments, as a cheap red flag on the change.

## Sources
- notes/items/gh-fallow-rs-fallow.md: the weakened-tests and added-suppression diff-risk rules (unmeasured)
- notes/items/gh-aaronontheweb-dotnet-slopwatch.md: Slopwatch: six whole-file rules for skipped tests, empty catches, sleeps in tests, warning pragmas and suppressions; each hit carries a rule ID, snippet and remediation line (unmeasured)
- notes/items/gh-tranhuuhuy297-narc.md: narc: about 30 diff rules flag skipped tests, deleted or loosened assertions, `|| true` in CI and lowered coverage thresholds, reporting only patterns the change introduced (unmeasured)
- sources/repos/Aaronontheweb__dotnet-slopwatch.md: rules SW001-SW004 and more; the docs say a disabled test satisfies the all-tests-passing signal (unmeasured)
- sources/repos/MykytaStel__repopilot.md: RepoPilot's review skill lists integrity signals (focused, skipped or removed tests, lost assertions, new suppressions) and says a green run does not answer them, since the run is what changed (unmeasured)
- sources/repos/smixs__code-quality.md: scripts/lib/tamper.ts; reports, never blocks

## History
- 2026-11-16 b57: created from fallow
- 2026-11-16 f-b57: moved from green-steps-or-the-agent-cheats to independent-verifier beside flag-new-ci-relaxations (verifier b57, log 8672): a weakening detector does not realize a path of green steps, as f-b46 ruled
- 2026-11-17 b72: Sources line from Slopwatch
- 2026-11-17 f-b75: Sources line from narc (verifier b75, log 11630), moved from green-steps-or-the-agent-cheats
- 2026-11-17 b86: Sources line from the Slopwatch repo note
- 2026-11-17 f-fix-b103: Sources line from the RepoPilot repo, moved from hack-diff-scan (verifier fix-b103, log 15218)
- 2026-11-18 b156: Sources line from the code-quality repo study
- 2026-11-18 b160: Sources line from the narc repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21348): sources/repos/tranhuuhuy297__narc.md line removed: notes/items/gh-tranhuuhuy297-narc.md already cites narc's same diff rules; a second study of one repository is not a second source; statement unchanged
