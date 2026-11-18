---
name: Write the ablation as one flag per context element
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Build the ablation into the prompter: one boolean flag per context element or feedback step, with everything else fixed, so each rung removes exactly one part.

## Sources
- notes/items/gh-plasma-umass-coverup.md: gpt_v2_ablated.py with with_coverage, with_get_info, with_imports and with_error_fixing
- notes/items/arxiv-org-abs-2605-05716.md: hold block order fixed and record it, since order alone moved scores by up to 62%, so a presence change is never confounded with an order change (proposed)
- sources/repos/plasma-umass__coverup.md: gpt_v2_ablated.py flags with_coverage, with_get_info, with_imports and with_error_fixing

## History
- 2026-11-16 b57: created from CoverUp
- 2026-11-17 b80: Sources line from the prompt-component factorial study
- 2026-11-18 b149: Sources line from the CoverUp repo study
