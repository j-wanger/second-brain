---
name: An approval mode did not enforce read-only; removing the capability did
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
One agent's plan mode advertised the same tool list as default mode, and a run made 199 Bash calls with zero denials. Backends that removed the capability, by sandbox or disabled tools, blocked writes.

## Sources
- sources/repos/VirtusLab__orca.md: run-cost study 11; claude 2.1.222; two other backends unverified

## History
- 2026-11-17 b108: created from the Orca repo
