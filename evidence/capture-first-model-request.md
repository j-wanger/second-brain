---
name: Capture what reached the model at a local provider endpoint
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Point the agent's provider base URL at a local capture server, keep the first request to the main model, and store its JSON body with hashes of the body and raw bytes.

## Sources
- notes/items/arxiv-org-abs-2610-37332.md: Sec. 4.1, request-capturer.py; the note adds that first-request capture misses anything loaded later

## History
- 2026-11-16 b19: created from the instruction-stack census
