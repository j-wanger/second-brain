---
name: Runtime tool creation helped strong models and hurt weak ones
kind: finding
attached_to:
  - {to: write-tools-during-the-task, as: evidence-}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
On the same 50 problems, the tool-creation scaffold took GPT-5-Nano from 44% to 14% and GPT-5-Mini from 60% to 58%, while GPT-5 rose 60% to 68% and Claude 4.5 Sonnet 62% to 76%.

## Sources
- notes/items/gh-openautocoder-live-swe-agent.md: paper Table 5, one run each; the authors say the weakest model did not grasp the tool goal and looped
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent Table 5 (GPT-5-Nano, GPT-5-Mini); same 50-problem single-sample design

## History
- 2026-11-16 b53: created from Live-SWE-agent
- 2026-11-16 m-b51: merged in tool-nudge-hurt-weak-models (b54): same Live-SWE-agent Table 5 finding; its Sources line and attachments (write-tools-during-the-task, select-changes-with-the-deployed-agent) moved here
- 2026-11-16 f-b53: evidence- to signed-off learn-the-context-policy removed (verifier b53, log 8034): a tool-creation scaffold, not a model editing its own context; evidence- on write-tools-during-the-task and evidence+ on select-changes-with-the-deployed-agent kept
