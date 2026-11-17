---
name: Runtime tool creation helped strong models and hurt weak ones
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence-}
---
On the same 50 problems, the tool-creation scaffold took GPT-5-Nano from 44% to 14% and GPT-5-Mini from 60% to 58%, while GPT-5 rose 60% to 68% and Claude 4.5 Sonnet 62% to 76%.

## Sources
- notes/items/gh-openautocoder-live-swe-agent.md: paper Table 5, one run each; the authors say the weakest model did not grasp the tool goal and looped

## History
- 2026-11-16 b53: created from Live-SWE-agent
