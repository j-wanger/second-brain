---
name: A flaky mark hid the test from the failure report
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
While a test was marked flaky, its failures printed as TODO and the report parser dropped them, so nobody could see a marked flake get worse.

## Sources
- notes/items/gh-nodejs-node-pull-65562.md: Node's status marks and reliability reports, read by the note author

## History
- 2026-11-16 b46: created from Node PR 65562
