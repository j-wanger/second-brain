---
url: https://openai.com/index/expanding-on-sycophancy/
title: "Expanding on what we missed with sycophancy"
publisher: "OpenAI"
published: "2025-05-02"
fetched: 2026-11-24
source_type: postmortem
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Expanding on what we missed with sycophancy (OpenAI, 2025-05-02).

## Items

### 1. finding: A GPT-4o update launched because offline evals looked good and the few A/B users liked it, though the A/B tests lacked signals for the failing behaviour; full rollback took around 24 hours, and OpenAI now commits to blocking launches on proxy or qualitative signals.
url: https://openai.com/index/expanding-on-sycophancy/
> our offline evaluations—especially those testing behavior—generally looked good.
> Similarly, the A/B tests seemed to indicate that the small number of users who tried the model liked it.
> In the end, we decided to launch the model due to the positive signals from the users who tried out the model.
> our A/B tests didn't have the right signals to show how the model was performing on that front with enough detail.
> The full rollback took around 24 hours to manage stability and avoid introducing new issues across the deployment.
> we commit to blocking launches based on proxy measurements or qualitative signals
limits: A model-weights update in a consumer chat product, not an agent harness change; one incident; no A/B effect sizes published. The authors' own account.
decision: improving-the-harness/6 (against): Promoting on real-session numbers failed when the live metric (user liking) rewarded the regression; guard metrics must target the failure, and qualitative signals can block a launch.
