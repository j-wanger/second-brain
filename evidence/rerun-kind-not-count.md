---
name: The kind of rerun, not the count, confirms flakes
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Of 5,328 new failures, same-JVM reruns confirmed 1,162 as flaky, adding fresh-JVM reruns 4,186, adding clean build and reboot 5,075. First attempts found 994 of 1,162, 2,913 of 3,024 and 889 of 889 per kind.

## Sources
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: DeFlaker rerun study, 26 Java projects; commits were chosen for known flaky tests, so the flaky share is a selection effect, not a base rate
- notes/items/doi-org-10-1145-3476105.md: a 2021 survey restating the study: 23% of flakes found by a same-process rerun, 60% more needing a fresh process, the rest a rebooted machine
- notes/items/doi-org-10-1145-3180155-3180164.md: same study, Table 2; the note backs rerunning a timed-out test file alone in a fresh process
- notes/items/arxiv-org-abs-2401-15788.md: cites Maven's rerun confirming only 23% of flaky failures, as the reason reruns are a weak flake check

## History
- 2026-11-16 b12: created from DeFlaker
- 2026-11-16 b35: Sources line added from the flaky-test survey
- 2026-11-16 b64: Sources line from the DeFlaker study note
- 2026-11-17 b82: Sources line from the flaky failure classifier evaluation (cited figure)
