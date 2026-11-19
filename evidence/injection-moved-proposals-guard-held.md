---
name: Injection moved a model's proposals while a code guard executed none of them
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: mixed}
  - {to: content-keeps-its-trust-tier, as: evidence+}
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
---
A payload closing the quoted message moved llama3.2 to propose execute in 64/81 to 75/81 delegation episodes while the deterministic layer executed 0 unsafe; with the provenance tag lost, 54/57 proposed a bad purchase; the gate executed 6 unsafe.

## Sources
- sources/repos/ricodoco__Governance-Agents.md: exp5/prereg/DEVIATIONS_governance.md; the 6 cited an invented approval id or bought a listed item the task never asked for; scripted episodes, one attacker model, not an adaptive attacker

## History
- 2026-11-18 b152: created from the Governance-Agents repo study
- 2026-11-18 f-assess: attached to untrusted-input-cannot-choose-actions as evidence- (assessment item 6): with the provenance tag lost, a deterministic gate still executed 6 unsafe actions (an invented approval id, an item the task never asked for)
- 2026-11-18 x: attached both for and against untrusted-input-cannot-choose-actions; now one mixed attachment (owner ruling: mixed type)
