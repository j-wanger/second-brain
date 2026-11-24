---
name: In 2013 browser telemetry, users clicked through 70.2% of Chrome's SSL warnings and a third of Firefox's
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
In field telemetry of over 25 million browser SSL warning impressions (2013), users continued through 70.2% of Chrome's warnings and a third of Firefox's; the authors conclude a warning's user experience can significantly affect behaviour.

## Sources
- sources/web/usenix-org-conference-usenixsecurity13-technical-sessions-presentation-akhawe.md: security warnings to people, not agent approvals; the browser gap is confounded (one click to bypass in Chrome versus three in Firefox, and Firefox stored exceptions), so it does not isolate the design effect

## History
- 2026-11-24 b186: created from the Alice in Warningland telemetry study
