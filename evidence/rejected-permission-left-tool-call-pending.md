---
name: A rejected permission left the pending tool call unanswered
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
When a permission request was denied, one agent CLI could emit turn_aborted without completing the pending tool call response, so a client that did not abort its own controller on that event hung indefinitely.

## Sources
- sources/repos/slopus__happy.md: packages/happy-cli/experiments/NOTES.md; probe scripts on a legacy tool-server path; no trial count or version stated

## History
- 2026-11-18 b156: created from the Happy repo study
