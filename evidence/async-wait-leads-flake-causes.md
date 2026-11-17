---
name: Waiting on asynchronous work is the leading cause of flaky tests
kind: finding
attached_to:
  - {to: wait-on-the-condition-not-time, as: evidence+}
---
In commit and pull-request studies of flaky tests, async wait led (37% and 78%) and concurrency followed (16% to 26%); Python projects differed, with network 42% and randomness 37%.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 survey of 76 papers, Sec. 3.1; mostly Java studies
- conflicts with: js-flake-causes-concurrency-led
- notes/items/arxiv-org-abs-2103-02669.md: in 235 UI flaky tests from web and Android projects, async wait (loading, rendering, animation timing) was about 45% of root causes; biased sample by the authors' threats

## History
- 2026-11-16 b35: created from the flaky-test survey
- 2026-11-16 b41: conflicts line added: the JavaScript flaky-test study found concurrency narrowly ahead of async wait
- 2026-11-16 f-b35: moved from evidence+ on time-bound-measures-the-platform to the new idea wait-on-the-condition-not-time (verifier b35, log 4795): async waits in general do not bear on time bounds around process launches
- 2026-11-17 b76: Sources line from the UI flaky tests study; statement unchanged
