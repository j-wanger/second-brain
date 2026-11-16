---
name: Fail a call when the served model is not the expected one
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
On every call, compare the response's model field with the expected backend and fail on a mismatch. It caught a gateway serving a fallback model during an outage and an endpoint that was an alias for another model.

## Sources
- notes/items/arxiv-org-abs-2611-01135.md: Sec. 6.3, openai_client.py lines 89-91

## History
- 2026-11-16 b19: created from the prompt-search null-result paper
