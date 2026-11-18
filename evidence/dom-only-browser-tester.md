---
name: Limit a browser tester to an allowlist of DOM tools with screenshots disallowed
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give a browser testing agent only an allowlist of browser-automation tools, disallow the screenshot tool, and run an isolated headless browser, so it verifies through DOM text, ids and accessibility roles rather than visual checks.

## Sources
- sources/repos/friedrichor__WebTestBench.md: eval/agent/claude_code.py and defect_detection.py; the prompt states a 100-call budget while code caps at 150 turns and blanks a run over the cap (unmeasured)

## History
- 2026-11-17 b125: created from the WebTestBench repo study
- 2026-11-17 f-b125: moved from consolidate-tools-by-task to tool-interface-is-context beside ref-tagged-compact-tree (verifier b125, log 17410): disallowing screenshots shapes what the agent observes, not a merge of tools
