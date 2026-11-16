---
name: "Report a flaky test as failed k out of n reruns"
merged_into: rerun-failures-on-same-code
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun a failing test N times and print "failed k out of N+1", so flakiness is a rate and a deflake fix gets a before-and-after number.

## Sources
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: Node runner --measure-flakiness; stress-test.yml repeats one test 1000 times to check a fix

## History
- 2026-11-16 b28: created, from Node's test runner
- 2026-11-16 f-b28: merged into rerun-failures-on-same-code (verifier b28, log 3638): that item already states rerunning failing tests and tracking each test's flakiness level; a size cap is no reason for a second item
