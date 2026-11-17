---
name: Automatic quarantine doubled the quarantined set within months
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
After automatic flaky-test quarantine began, quarantines doubled within months and manual quarantining ended; the system's description gives no rule for how a test leaves quarantine.

## Sources
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: the note reads the missing exit rule as the risk; the doubling's cause is not measured

## History
- 2026-11-16 b44: created from Dropbox's Athena post; an exception list with no stated exit grew
