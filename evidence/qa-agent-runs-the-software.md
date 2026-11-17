---
name: A QA agent runs the software and reports what it could not verify
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
A QA agent exercises the changed software itself, leaving tests to CI; after three failed attempts it switches approach, and after two failed approaches it reports what it could not verify.

## Sources
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: OpenHands qa-changes skill; unmeasured

## History
- 2026-11-16 b48: created from OpenHands' verification-stack post
