---
name: Some refined, larger prompts lost a pass the smaller one had
status: dropped
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
7.3% of refined prompts, each adding one context part, lost a pass that the smaller prompt had: more context sometimes hurt.

## Sources
- notes/items/arxiv-org-abs-2302-06527.md: RQ5
- notes/items/gh-githubnext-testpilot.md: repo study: removing any prompt part raised failures or cut coverage, yet adding the function body sometimes broke a passing test; per-component table unread

## History
- 2026-11-16 b54: created from TestPilot
- 2026-11-16 b57: Sources line from the TestPilot repo study
- 2026-11-16 f-b54: dropped (verifier b54, log 8165): in the same ablation removing any refiner hurt, and keep-loaded-context-small concerns context loaded every turn, not a one-shot prompt; the 7.3% held as a qualifier on grow-prompt-after-weak-result
