---
name: Stop a feedback loop when the same failure repeats
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Fingerprint each failure or warning fed back to an agent; when the same signature repeats (twice for one stop hook, three times in a row for one reviewer), stop the loop and report blocked instead of resending it.

## Sources
- sources/repos/navels__neal.md: one finding blocking 3 rounds is terminal (unmeasured)
- sources/repos/nju-websoft__PairCoder.md: static-analysis fix loop stops on a repeated error; no blocked report
- notes/items/gh-blader-taskmaster.md: proposed from the hook's dedupe; one continuation per failure signature, BLOCKED on a repeat (unmeasured)
- notes/items/gh-nicobailon-pi-subagents.md: the watchdog declares a stalemate after three identical warnings in a row and ends the turn
- notes/items/arxiv-org-abs-2402-13521.md: the repair loop stops when the same failing test set repeats twice, with a cap of 5 tries; no blocked report
- sources/repos/owainlewis__machinist.md: Machinist agent.py iterate(): at most three repair passes; a pass that leaves the head unchanged while the same CI checks still fail ends the run as blocked
- sources/repos/AlexITC__expense-tracker.md: extraction retry injects the failure as a correction section, at most 3 attempts, and stops early when the same failure repeats; it keeps the best result rather than reporting blocked

## History
- 2026-11-16 b14: created from Taskmaster
- 2026-11-16 b14: Sources line from pi-subagents; statement (this batch's own item) widened to cover a reviewer's repeated warnings
- 2026-11-16 b49: Sources line from TGen; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-18 b144: Sources line from the pi-subagents repo
- 2026-11-18 b144: Sources line from the PairCoder repo
- 2026-11-18 b148: Sources line from the TGen OSF archive
- 2026-11-18 b148: Sources line from the Machinist repo study
- 2026-11-18 f-b144: nicobailon__pi-subagents line removed (verifier b144, log 19445): the note line already records the watchdog's stalemate after three identical warnings; a paper and its own repo, or a second study of one repository, is not a second source
- 2026-11-18 f-b143: Sources line from the neal repo study, moved from the dropped rival reopened-finding-blocks-run (verifier b143, log 19406); statement unchanged
- 2026-11-18 f-b148: verifier b148 (log 19798): the TGen paper note already cites this same repeat-stop loop of the same main.py, so one repository was cited twice; osf__tgen-e3jy6 line removed; statement unchanged
- 2026-11-18 f-fix-b147: verifier fix-b147 (log 20121): the moved neal line now carries 'distinct rounds' (not 'three times in a row'), the terminal block and the unmeasured hedge; the verifier's full wording (canonical id, file paths) overruns the 150-word cap and is held for an owner ruling; statement unchanged
- 2026-11-18 f-fix-b151: verifier fix-b151 (log 20641): the shortened line read as a round cap; it now says one finding recurring across 3 blocking rounds is terminal, within the same word room; statement unchanged
