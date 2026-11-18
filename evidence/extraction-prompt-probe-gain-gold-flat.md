---
name: A new extraction prompt raised a recall probe while gold F1 stayed within noise
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A new memory-extraction prompt raised runs extracting a fact on an under-extraction probe from 333/375 (89%) to 360/375 (96%), while semantic F1 on golds moved 0.628 to 0.638 (test) and 0.654 to 0.633 (train), inside noise of about 0.025.

## Sources
- sources/repos/getzep__graphiti.md: spec/c2-default-extraction-prompt.md; 455 test and 400 train gold rows; one model with no reasoning and vendored data sections, while the prompt ships to all users on all models

## History
- 2026-11-17 b127: created from the Graphiti repo study; the authors read the gold moves as no clear gain or loss
