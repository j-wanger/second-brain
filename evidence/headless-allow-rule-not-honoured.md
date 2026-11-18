---
name: A headless agent CLI ignored an allow rule for writes
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
With a coding-agent CLI in headless mode and prompts disabled, a settings allow rule for Write was not honoured; the harness had to use edit-accepting mode plus explicit deny rules on other directories.

## Sources
- sources/repos/perplexityai__SPACE.md: references/harness.md, listed among things that cost a run in calibration; CLI version not stated

## History
- 2026-11-18 b148: created from the SPACE repo study
