---
name: A one-in-two pass threshold lets a real race pass as a flake
aliases: [intermittent mark threshold, retrigger masking]
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Read in code, a CI marks a job intermittent when at most half its runs fail, so one pass in two earns the mark; a job-level mark also counts a rerun that never ran the failing test.

## Sources
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: Treeherder's browser-side mitten rules and server-side marking read in code; the docs concede a regression is sometimes assumed intermittent; Firefox try pushes see 3 to 10% of jobs fail, mostly intermittent

## History
- 2026-11-16 b9: created from the Treeherder Confirm Failure note
