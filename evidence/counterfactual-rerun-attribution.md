---
name: Attribute a failure by editing a step and rerunning
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Form a hypothesis about the failing step, edit that message or plan, and rerun from there; the rerun shows whether the failure goes away, so blame rests on an intervention rather than a reading of the trace.

## Sources
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: the survey's dynamic family (DoVer, TraceElephant, AgentFail); the note calls it the strongest family
- notes/items/arxiv-org-abs-2505-00212.md: the note proposes replaying a recorded failed run with one input changed and checking whether the outcome flips, instead of a model judge; needs resumable runs (unmeasured)

## History
- 2026-11-16 b66: created from the trajectory-analysis survey
- 2026-11-17 b76: Sources line from Who&When; statement unchanged
