---
id: improving-the-harness/2
theme: improving-the-harness
question: Should the agent be improved by changing the scaffold or the weights?
principle: Improve the agent through scaffold edits kept removable and scored one by one when traceable credit matters; weight changes can raise solve rates but hide which change earned a gain.
check: 'Open the improvement log. PASS: every scaffold edit has its own version id and a recorded score with that edit alone removed, and any weight or joint change has a scaffold-only arm (and, for a joint change, a weights-only arm) scored on the same eval. PARTIAL: edits are versioned but scored only as batches or versions, or a weight or joint change lacks its comparison arms. GAP: edits are unversioned, or no score exists per edit or per version.'
status: proposed
ideas:
- improve-scaffold-before-weights
- finetune-on-agent-trajectories
- optimize-scaffold-and-weights-together
loose:
- mix-agent-training-data
from:
- improving-the-harness/3
audit: passes
---
**Default:** Improve the agent through scaffold edits kept removable and scored one by one when traceable credit matters; weight changes can raise solve rates but hide which change earned a gain. Scaffold means prompts, memory, tools and control logic that the harness versions and can revert; an edit that removes or weakens a safety or boundary control is outside any automated loop per [decision: "What wins when the automated improvement loop and a safety control disagree?"], which takes precedence. Score any weight change, or joint scaffold-and-weight change, against a scaffold-only arm on the same eval. The store holds this as a comparison, not an ordering; the only 'fine-tune last' rule is DSPy's unmeasured guide.
**Why:** A scaffold edit can be removed and scored by ablation, while a gain inside the weights cannot be traced to one change. Weight tuning did raise scores, alone on stronger-model trajectories and further when combined with prompt optimization, but a joint gain does not show which lever earned it.
**Changes when:** You control a tunable model and need the larger gain more than per-change credit: trial scaffold and weights optimized together against each lever alone on your eval. Joint optimization beat either lever alone on 7-8B LM pipelines (up to 6% over prompts alone), beat weights alone on one extraction subset, and was up to 3x more sample-efficient than RL alone on reasoning tasks; none of these were multi-step agents. On reasoning rather than multi-step tasks a scaffold-only loop gained little in one study.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
