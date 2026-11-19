---
name: "Norm gains held where the task never named the norm"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
On 670 norm associations the task statement never mentions, mined norms raised compliance by about 6 to 9 points across three models, all intervals above zero.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: data/expected.json and docs/reproduction.md; one run per task; the arms' prompts differ

## History
- 2026-11-17 b104: created from the RepoNorm repo study
- 2026-11-19 b169: sign on keep-loaded-context-small changed from evidence+ to evidence- (consolidation role flag): more always-loaded content (mined norms) raised compliance, which limits the claim, as its sibling omitted-conventions-broke-every-run does
