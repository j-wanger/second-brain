---
url: https://metr.org/blog/2026-02-24-uplift-update/
title: "We are Changing our Developer Productivity Experiment Design"
publisher: "METR"
published: "2026-02-24"
fetched: 2026-11-24
source_type: eval-report
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: We are Changing our Developer Productivity Experiment Design (METR, 2026-02-24).

## Items

### 1. finding: METR's follow-up RCT (57 developers, 800+ tasks) estimated -18% (CI -38% to +9%) for returning developers and -4% (CI -15% to +9%) for new ones; 30% to 50% said they withheld tasks rather than do them without AI, making the estimate likely a lower bound, and METR considers randomizing at developer level instead.
url: https://metr.org/blog/2026-02-24-uplift-update/
> We have data from 57 developers, across 143 repos, and 800+ tasks.
> For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% with a confidence interval between -38% and +9%.
> Among newly-recruited developers the estimated speedup is -4%, with a confidence interval between -15% and +9%.
> When surveyed, 30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI.
> these effects make it likely that our estimate reported above is a lower-bound on the true productivity effects
> An alternative design is to randomize at the developer level instead of the task level
limits: Sign convention is implied, not stated (negative = less time with AI per page usage). Both intervals cross zero. METR also says its time measurements are unreliable. Experienced open-source developers only.
decision: evaluation/10 (condition): The Default's task-level randomization breaks once users rely on the tool and refuse the no-tool arm; METR moves to developer-level randomization and observational data.
