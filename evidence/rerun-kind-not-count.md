---
name: The kind of rerun, not the count, confirms flakes
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Of 5,328 new failures, same-JVM reruns confirmed 1,162 as flaky, adding fresh-JVM reruns 4,186, adding clean build and reboot 5,075. First attempts found 994 of 1,162, 2,913 of 3,024 and 889 of 889 per kind.

## Sources
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: DeFlaker rerun study, 26 Java projects; commits were chosen for known flaky tests, so the flaky share is a selection effect, not a base rate

## History
- 2026-11-16 b12: created from DeFlaker
