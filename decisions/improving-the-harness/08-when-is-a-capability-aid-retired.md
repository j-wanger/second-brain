---
id: improving-the-harness/8
theme: improving-the-harness
question: When is a capability aid retired?
principle: Record the failure and model each capability aid compensates for, and remove it for a model only when a re-test including hard tasks shows that failure has stopped.
check: 'List the harness''s capability aids (reminders, forced tools, context resets, per-model prompt lines). PASS: each carries a written ''compensates for: <failure>, <model>'' note, and each aid removed at the last model change has a recorded re-test on the hard task tier showing the trigger fired and the failure did not recur. PARTIAL: notes exist but removals lack the hard-tier re-test or evidence the trigger fired. GAP: no notes, or aids removed with no re-test.'
status: proposed
ideas:
- scaffolding-expires-with-the-model
loose: []
from:
- improving-the-harness/10
audit: passes
---
**Default:** Record the failure and model each capability aid compensates for, and remove it for a model only when a re-test including hard tasks shows that failure has stopped. Capability aids are prompts, context resets, periodic reminders and forced tools; boundary and safety controls never retire this way [decision: "What wins when the automated improvement loop and a safety control disagree?"], and cutting an aid's instruction text needs [decision: "Who may delete or cut instruction text, and on what evidence?"]. The re-test must show the aid's trigger was exercised, since zero failures in n chances still allows a rate near 3/n.
**Why:** An aid added for one model's weakness can constrain a stronger one: a todo reminder injected for forgetful models was read as an order by later ones and removed. Prompt cuts that looked free on easy tasks took one agent from 60% to 0% on hard ones.
**Changes when:** The aid's gain transfers across models, so it is not tied to one model's weakness: keep it. One controlled study rejected a shrinking scaffold gap as models improved, so re-test rather than assume aids expire.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
