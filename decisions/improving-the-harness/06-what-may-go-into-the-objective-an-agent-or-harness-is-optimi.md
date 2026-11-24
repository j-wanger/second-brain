---
id: improving-the-harness/6
theme: improving-the-harness
question: What may go into the objective an agent or harness is optimized against?
principle: Keep misbehaviour detectors and unvalidated quality proxies out of any reward or selection an agent is optimized against; use them as alarms audited against held-out ground truth.
check: 'List every signal that feeds a reward, candidate selection or a send-back gate, and classify each as (a) a check against a written requirement or ground-truth outcome (a verifier grading against agreed done-criteria counts here) or (b) a misbehaviour detector or quality score not yet shown to track outcomes. PASS: no (b) signal feeds the objective, and every (b) signal kept as an alarm has a recall measurement on held-out labels taken after the last change to the detector or the optimized agent. PARTIAL: no (b) in the objective, but alarm recall is unmeasured or predates the last change. GAP: any (b) signal feeds reward, selection or a gate.'
status: proposed
ideas:
- keep-detectors-out-of-the-objective
- graded-verdicts-when-judge-is-reward
loose:
- cost-penalty-within-reward-tier
- credit-calls-not-episodes
from:
- improving-the-harness/8
audit: passes
---
**Default:** Keep misbehaviour detectors and unvalidated quality proxies out of any reward or selection an agent is optimized against; use them as alarms audited against held-out ground truth. A send-back check enforcing a written requirement stays allowed [decision: "Where are standing corrections enforced?"], but a smell, coverage or code-structure score gates nothing until shown to track real outcomes, and for such scores this decision takes precedence. When a model judge is the reward, give each criterion at least three grades and keep hack detection a separate alarm.
**Why:** With a monitor in the reward, a coding agent kept hacking while the monitor's recall fell to near zero. Pass/fail judge verdicts cannot show a policy stretching its scores away from the cutoff; three grades can.
**Changes when:** A detector in the reward is refreshed against new hacks and audited on held-out labels: in coding training a hack-classifier penalty and one added tag detector each cut hacking, so that setup is the case to test before admitting a detector.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
