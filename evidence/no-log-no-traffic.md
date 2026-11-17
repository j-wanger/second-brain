---
name: No evidence log, no traffic
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a proxy cannot write its flow log, it exits instead of letting traffic through unrecorded, so the evidence log is complete whenever traffic passed.

## Sources
- notes/items/gh-mitmproxy-mitmproxy.md: mitmproxy addons/save.py prints to stderr and calls sys.exit(1) on a failed write; its comment says it would rather crash than let traffic through unrecorded

## History
- 2026-11-17 b77: created from mitmproxy
