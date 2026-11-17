---
name: Retry each action inside the tool and log a typed reason per failed attempt
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
The tool retries each action until a checkable state or deadline, with backoff [0, 20, 100, 100, 500] ms, logging a typed reason per failed attempt (not visible, intercepted, missing state), so a timeout explains itself.

## Sources
- notes/items/gh-microsoft-playwright.md: Playwright server/dom.ts _retryAction and injectedScript.ts checkElementStates

## History
- 2026-11-17 b75: created from Playwright
