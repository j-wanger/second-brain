---
repo: asheshgoplani__agent-deck
lens: removal
---
## Items

### instance: Dropped an ambiguous "waiting" status as the worker-finished signal, which left conductors polling artifacts; workers now print a completion sentinel and a `[DONE]` event fires on the Stop hook edge (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - **Conductors now get a trustworthy worker-"finished" signal** ([#1186](https://github.com/asheshgoplani/agent-deck/issues/1186)). The worker prints a completion sentinel (`===AGENTDECK_DONE=== status=… summary=…`) and agent-deck emits a real `[DONE] Child finished` event on the Stop hook edge instead of the ambiguous "waiting" status, so conductors no longer have to poll artifacts to know a task finished.
