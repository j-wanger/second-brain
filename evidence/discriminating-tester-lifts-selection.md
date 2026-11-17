---
name: A tester trained to separate right from wrong code lifted selection
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Training a tester on how its tests split candidate solutions raised unit-test accuracy 37.8%, one-shot code 5.3% and Best-of-N 9.0% on average; a trained 4B tester lifted another model's Best-of-N about 5.5%. Single runs, no variance.

## Sources
- notes/items/arxiv-org-abs-2506-03136.md: CURE abstract and Sec. 4; 14B LiveBench unit-test accuracy 27.8 to 73.3
- notes/items/arxiv-org-abs-2506-03136.md: the 4B tester lifted GPT-4o-mini Best-of-N, so the tester transfers to a different coder
- notes/items/gh-gen-verse-cure.md: repo note; Table 3 says the BoN numbers come from a single run
- sources/repos/Gen-Verse__CURE.md: README says the 4B tester improved Best-of-N for GPT-4o-mini and GPT-4.1-mini coders; numbers only in a figure

## History
- 2026-11-16 b26: created from CURE
- 2026-11-16 b28: Sources line added, from the CURE repo
- 2026-11-16 f-b26: moved from independent-verifier to measure-checker-on-a-panel (verifier b26, log 3250): CURE's tester is the same model as the coder, so it does not support a separate judge; it shows a checker scored on rejecting wrong code; statement unchanged
- 2026-11-17 b94: Sources line from the CURE repo note
