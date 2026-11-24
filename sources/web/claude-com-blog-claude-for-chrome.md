---
url: https://claude.com/blog/claude-for-chrome
title: "Piloting Claude for Chrome"
publisher: "Anthropic"
published: "August 25, 2025"
fetched: 2026-11-24
source_type: engineering-blog
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Piloting Claude for Chrome (Anthropic, August 25, 2025).

## Items

### 1. technique: Claude for Chrome asks before high-risk actions (publishing, purchasing, sharing personal data), blocks high-risk site categories; mitigations cut prompt-injection success from 23.6% to 11.2% over 123 test cases in autonomous mode.
url: https://claude.com/blog/claude-for-chrome
> Claude asks users before taking high-risk actions like publishing, purchasing, or sharing personal data.
> We conducted extensive adversarial prompt injection testing, evaluating 123 test cases representing 29 different attack scenarios.
> When we added safety mitigations to autonomous mode, we reduced the attack success rate of 23.6% to 11.2%,
> Additionally, we've blocked Claude from using websites from certain high-risk categories such as financial services
limits: The 23.6% to 11.2% drop is in autonomous mode and comes from system prompts, blocked sites and classifiers together, not from confirmations; vendor test set.
decision: map/2 (supports): A named small level A (publish, purchase, share personal data) gets consent, while whole high-risk categories are fenced by a rule outside the agent.
