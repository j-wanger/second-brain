---
name: Sweep answer-time effort with graded verbosity prompts and report tokens
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Sweep answer-time compute with five system prompts, from answer-only to recompute and double-check, and report accuracy beside average answer-time and offline tokens.

## Sources
- sources/repos/letta-ai__sleep-time-compute.md: prompts/system/convo_verbosity_0.txt to convo_verbosity_4.txt and evaluate_stateful_aime.py (unmeasured)

## History
- 2026-11-18 b138: created from the sleep-time-compute repo study
