---
id: verification/6
theme: verification
question: Where are standing corrections enforced?
principle: Turn each standing correction that adds a step into a check at the moment it applies, able to send work back, rather than leaving it as advice.
check: 'List the standing corrections a person stated in the agent''s instructions, memory and review notes that require an extra step (for example ''run X before Y'', ''check held lines''). For each, look for code that runs where it applies (pre-action hook, artifact lint, delivery gate) and can block or return the work. PASS: every listed correction has such a check, and quality or smell detectors only warn. PARTIAL: some step-adding corrections remain text only. GAP: none is enforced by a check, or a quality detector blocks work.'
status: proposed
ideas:
- enforce-advice-at-action-points
- advise-not-gate-quality-checks
loose: []
from:
- verification/7
audit: passes
---
**Default:** Turn each standing correction that adds a step into a check at the moment it applies, able to send work back, rather than leaving it as advice. Moments are before an action, on an artifact and at delivery; bans on actions go into the mechanism of [decision: "Where do the agent's restraints, budget, stop switch and authority ceiling live?"]. Quality or misbehaviour detectors stay advisory alarms, not send-back gates, per [decision: "What may go into the objective an agent or harness is optimized against?"]. This covers corrections a person states as standing rules; a lesson inferred from one failed run stays a note until it recurs, and an agent's stated request for a missing tool or context is neither, being built as a trial when it arises: both follow [decision: "What triggers a harness change, and where is the fix made?"].
**Why:** An agent holding a correction in memory or prompt often repeats the mistake, and advice alone was mostly not followed. Gating on a quality detector makes it part of selection, which invites gaming of the detector.
**Changes when:** On your runs prose matches the check at lower cost (an edit-time guard gained nothing over the same rules as prose; with 40 conventions short prose came close to lint rules): keep the prose.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
