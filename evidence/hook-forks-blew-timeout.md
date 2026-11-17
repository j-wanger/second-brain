---
name: Process launches in a hook blew its timeout on Windows
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
Context-injecting hooks forking about 130 processes per fire took 7.1 to 10.2 s on Windows against a 10 second hook timeout, so the host discarded the plan; one process per event cut it to 0.33 s.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: CHANGELOG.md; one machine, three fires before the change, Windows Git Bash only

## History
- 2026-11-17 b101: created from the planning-with-files repo study
