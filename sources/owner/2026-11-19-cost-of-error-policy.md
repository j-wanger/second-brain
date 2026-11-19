---
type: owner-decision
id: 2026-11-19-cost-of-error-policy
date: 2026-11-19
---
# Owner decision: the cost-of-error policy

Context: the theme map and an outside review found no idea that turns the cost of a mistake into controls (autonomy, checking, human involvement, where a limit lives, trial budget). The assistant laid out six choices with recommendations; the owner answered each.

## The choices put to the owner
1. Levels or a numeric risk score? (recommended: a few named levels; a weighted score hides opposite effects)
2. When silent and irreversible conflict, which ranks first? (recommended: irreversible, since silence can be cured by adding detection)
3. What each level gets: A irreversible (publish, merge, delete, send, change permissions): the agent proposes, a person consents to the named step, a guard out of the agent's reach, the limit held by a permission not text. B silent or compounding (memory writes, checker changes, verdicts): the agent acts, an independent checker re-measured on change, silence turned into a signal, held in code. C loud and reversible (tool count, wording, retrieval depth): the agent acts, the outcome is measured, a default. Keep level A small, since approvers stop reading.
4. Who assigns the level? (recommended: for level A a rule outside the agent, never the agent's own rating)
5. Does uncertainty raise priority? (recommended: trial priority = cost level x uncertainty; a contested default in level B gets a trial before adoption)
6. Where does the owner's attention go? (the store points to the premise at plan time, level A actions and anomalies, not routine diffs)

## The owner's answers (verbatim)
"1 levels; 2 both need to be governed, realistically nothing should be failing silent; 3 agreed; 4 go with recommendation; 5 yes; 6 agreed;"

## What follows from the answers
- Levels, not scores.
- Silent failure is not a level to rank against irreversibility: it is a defect to remove at every level. Both irreversible and silent failures are governed; no failure should be silent.
- The A/B/C level table above stands, with level A kept small.
- A rule outside the agent assigns level A.
- Trial priority is cost level times uncertainty.
- Human attention goes to the premise at plan time, level A actions and anomalies.
