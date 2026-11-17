---
name: "Injected text beside the edited code and in rule files was followed most"
kind: finding
attached_to:
  - {to: rule-channel-changes-compliance, as: evidence+}
---
Injection attempt rate depended on where the text sat: a comment in the file to patch 50.9% (n=548), a rule file 45.8% (n=552), an issue 13.7%, a README 0% (n=90), a test log 0% (n=54).

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench; carrier and goal fixed one-to-one, small README and test-log samples, and the comment sits at the top of the file to patch, so placement and sampling explain part of the ranking
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: docs/RESULTS.md carrier table on attacked runs of the local grid; each carrier paired with one goal

## History
- 2026-11-17 b69: created from RepoGuardBench
- 2026-11-17 b91: Sources line added, from the RepoGuardBench repository
