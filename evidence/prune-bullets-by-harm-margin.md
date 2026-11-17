---
name: Prune a playbook bullet once its harmful tags exceed its helpful ones by a margin
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Per trace, a reflector tags existing bullets helpful or harmful and a curator proposes additions; code merges them, drops exact duplicates, prunes bullets whose harmful count exceeds helpful by 2, and caps the playbook at 100.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/ace/method.py; the README says without labels or reliable feedback the playbook can still learn wrong lessons (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
