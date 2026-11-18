---
name: Mark from the trace whether each changed resource was seen
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
For each resource a candidate changed, scan the trajectory for an exact read or injection of its content and mark it observed, attempted-failure, not-observed or unknown. This proves exposure, not cause.

## Sources
- notes/items/gh-rsi-gear-gear.md: Gear's modification_use.py; the note adds that a change winning while never observed is noise, and one losing while never read was not tested
- sources/repos/rsi-gear__gear.md: modification_use.py statuses; missing logs, unsupported execution or mismatched content never establish absence

## History
- 2026-11-16 b23: created from Gear
- 2026-11-18 b153: Sources line from the Gear repo study; statement unchanged
