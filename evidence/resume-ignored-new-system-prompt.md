---
name: A resumed agent session ignored a newly passed system prompt
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A probe found a coding-agent CLI's appended system prompt fixed at session creation: a resumed spawn passed a new marker and the model answered the old one, while model and tool-server settings were re-read per spawn.

## Sources
- sources/repos/enes-alatas__spool.md: CLI 2.1.276; seen first in production, a loop running a two-day-old prompt without its fleet rules; effort, add-dir and permission-mode not measured

## History
- 2026-11-17 b123: created from the spool repo study
