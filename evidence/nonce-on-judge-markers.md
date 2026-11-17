---
name: Mark the judge's transcript delimiters with a per-run nonce
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
For a model judge's transcript, put a random code of 8 or more characters on every message header, tool-call line and begin or end line, and tell the judge that a marker without the code is message text.

## Sources
- notes/items/gh-meridianlabs-ai-inspect-scout.md: Inspect Scout's prompt.py and check_nonce; stops a monitored agent forging an end-of-transcript marker or fake tool errors; unmeasured
- sources/repos/OpenHands__extensions.md: a PR reviewer fences untrusted PR text with markers carrying a fresh 16-byte nonce per render and restates the rule after; the code says this frames, not enforces, a boundary; unmeasured

## History
- 2026-11-16 b22: created from Inspect Scout
- 2026-11-17 b101: Sources line from the OpenHands PR reviewer
