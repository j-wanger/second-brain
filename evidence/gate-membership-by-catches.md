---
name: Choose a gate's tests by their recorded catches
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Count each test's real pass-to-fail transitions from suite and CI records. A test with no real transition over many changes moves out of the blocking gate or is deleted; one that caught a break the gate missed moves in.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: the note's proposal, inferred and unmeasured, from the 1.23% finding
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: count clean transitions only after labelling flakes, or a history-based cut keeps flaky tests and drops quiet ones; records undercount earlier catches, so move quiet tests to a rarer run and delete only with a reason (inferred)
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: Aviator's placement rule: fast checks early, slow and rarely failing checks late; a test that never fails is not worth running
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: a builder joins the queue only if it catches enough failures and the cycle stays in budget (median under 40 minutes)

## History
- 2026-11-16 b32: created from the Google SWE book ch. 23
- 2026-11-16 b35: Sources line added from the TAP paper
- 2026-11-16 b40: Sources line from Tian Pan's merge-queue post
- 2026-11-16 b43: Sources line from Chromium's commit-queue doc; statement unchanged
