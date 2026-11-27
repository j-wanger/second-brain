---
name: "Show the optimizer its recent feedback; repeats may mean too-small changes"
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Give the rewriting call its last N feedbacks; a momentum variant also shows past values and says similar feedback across steps may mean the changes are insufficient, though checker or context issues can also repeat it.

## Sources
- notes/items/gh-zou-group-textgrad.md: TextGrad optimizer_prompts.py, gradient memory and momentum (unmeasured)
- sources/repos/zou-group__textgrad.md: in the released code the momentum optimizer's prompt builder returns nothing and TGD's gradient_memory text is never placed in a template, so neither reaches the prompt (the case to avoid, unmeasured)

## History
- 2026-11-17 b73: created from the TextGrad repo study
- 2026-11-18 f-b165: Sources line from the zou-group TextGrad repo study (verifier b165, missed at log 21865): the released code applies neither momentum nor gradient memory, which the earlier line presents as working
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
