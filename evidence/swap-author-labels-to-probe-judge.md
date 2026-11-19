---
name: Swap or shuffle author labels to probe a judge's label bias
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: vary-what-should-not-matter-to-a-judge, as: technique}
---
Show the judge a source name beside each candidate, in true, reversed or randomly shuffled assignment, so a change in its verdict separates the effect of the label from the effect of the content.

## Sources
- sources/repos/ArjunPanickssery__self_recognition.md: prompts.py label template and experiments.py shuffle; the repo states no numbers in text

## History
- 2026-11-17 b88: created from the self-recognition paper's code repo
- 2026-11-19 b168: attached to vary-what-should-not-matter-to-a-judge as technique (promotion pass): separates a label's effect from the content's; kept on independent-verifier, where it shows self-preference
