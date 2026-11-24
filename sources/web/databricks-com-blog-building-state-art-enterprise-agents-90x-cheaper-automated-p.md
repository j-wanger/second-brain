---
url: https://www.databricks.com/blog/building-state-art-enterprise-agents-90x-cheaper-automated-prompt-optimization
title: "Building State-of-the-Art Enterprise Agents 90x Cheaper with Automated Prompt Optimization"
publisher: "Databricks AI Research"
published: "2025-09-24"
fetched: 2026-11-24
source_type: engineering-blog
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Building State-of-the-Art Enterprise Agents 90x Cheaper with Automated Prompt Optimization (Databricks AI Research, 2025-09-24).

## Items

### 1. finding: With gpt-4.1, GEPA prompt optimization gained +2.1 points vs +1.9 for SFT and was ~20% cheaper to serve than the SFT model; combining GEPA with SFT performed 2.7% over SFT alone.
url: https://www.databricks.com/blog/building-state-art-enterprise-agents-90x-cheaper-automated-prompt-optimization
> SFT gpt-4.1 gained +1.9 points over baseline.
> GEPA-optimized gpt-4.1 gained +2.1 points, slightly exceeding SFT.
> GEPA-optimized gpt-4.1 is ~20% cheaper to serve than SFT-optimized gpt-4.1, while delivering better quality.
> we can maximize absolute quality by combining GEPA with SFT which performs 2.7% over SFT alone
limits: Vendor blog; a subset of one information-extraction benchmark; one model; no trial counts or intervals; SFT serving cost estimated from published pricing; the SFT gain itself is small.
decision: improving-the-harness/2 (supports): Measured scaffold (prompt) edit matched weight edit at lower cost; stacking both raised quality further at a cost, a stated trade-off for when to add weights.
