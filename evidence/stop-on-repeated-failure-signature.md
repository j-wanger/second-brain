---
name: Stop a feedback loop when the same failure repeats
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Fingerprint each failure or warning fed back to an agent; when the same signature repeats (twice for one stop hook, three times in a row for one reviewer), stop the loop and report blocked instead of resending it.

## Sources
- notes/items/gh-blader-taskmaster.md: proposed from the hook's dedupe; one continuation per failure signature, BLOCKED on a repeat (unmeasured)
- notes/items/gh-nicobailon-pi-subagents.md: the watchdog declares a stalemate after three identical warnings in a row and ends the turn
- notes/items/arxiv-org-abs-2402-13521.md: the repair loop stops when the same failing test set repeats twice, with a cap of 5 tries; no blocked report
- sources/repos/AlexITC__expense-tracker.md: extraction retry injects the failure as a correction section, at most 3 attempts, and stops early when the same failure repeats; it keeps the best result rather than reporting blocked
- sources/repos/nicobailon__pi-subagents.md: watchdog stalemateRepeats 3
- sources/repos/nju-websoft__PairCoder.md: static-analysis fix loop stops on a repeated error; no blocked report
- sources/repos/osf__tgen-e3jy6.md: TGen archive main.py: test memory per round; the same failing cases for MEM_MATCH_LIMIT = 2 rounds ends the loop as AI FAILED RESOLUTION
- sources/repos/owainlewis__machinist.md: Machinist agent.py iterate(): at most three repair passes; a pass that leaves the head unchanged while the same CI checks still fail ends the run as blocked

## History
- 2026-11-16 b14: created from Taskmaster
- 2026-11-16 b14: Sources line from pi-subagents; statement (this batch's own item) widened to cover a reviewer's repeated warnings
- 2026-11-16 b49: Sources line from TGen; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-18 b144: Sources line from the pi-subagents repo
- 2026-11-18 b144: Sources line from the PairCoder repo
- 2026-11-18 b148: Sources line from the TGen OSF archive
- 2026-11-18 b148: Sources line from the Machinist repo study
