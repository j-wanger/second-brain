---
name: Act, wait for the page to settle, return a compact outcome
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Register dialog and popup handlers before an action, wait up to 100 ms for a navigation, then for a DOM quiet for 100 ms capped at 3 s, all scaled by throttle multipliers; return only navigation, dialog and new pages.

## Sources
- notes/items/gh-chromedevtools-chrome-devtools-mcp.md: src/utils/WaitForHelper.ts waitForEventsAfterAction; a quiet window does not prove the action caused what followed
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: the repo again; WaitForHelper.ts, 100 ms quiet window and 3000 ms cap scaled by CPU and network multipliers

## History
- 2026-11-17 b79: created from the chrome-devtools-mcp repo study
- 2026-11-17 b90: Sources line from the chrome-devtools-mcp repo
