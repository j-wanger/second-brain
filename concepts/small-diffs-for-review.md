---
name: Large or mixed changes can hide bugs from review
aliases: [single-purpose changes for review]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: small-shards-localize-failures, type: overlaps, why: "shared: a large change can be split into smaller parts where that helps; differs: that one makes a test failure point to its cause, this one lets review see the bug at all"}
  - {to: run-the-change-to-verify, type: supports, why: "bugs review cannot see in a diff are left to executed checks"}
---
In one study, review agents caught fewer bugs in larger diffs, mixed-type diffs and bug-fix changes. Scope each change coherently for its review; size and mix prompt a closer look or a split, not a fixed limit.

## Implementations
- notes/items/arxiv-org-abs-2610-13668.md: keep lanes small and single-purpose, and let CI own runtime and platform bugs, since review agents rarely run code (inferred)
- sources/repos/github__gh-stack.md: a stacked-PR tool's skill tells the agent to plan the split into dependent review layers before writing code, since splitting finished work on one branch afterwards is the failure mode (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: source changes go to a separate builder agent told to reject any task over 200 new or 150 modified lines and ask for it to be split, giving the user a reviewable boundary (unmeasured)
- sources/repos/uber__submitqueue.md: a review skill splits a change into reviewer assignments of at most 15 files or about 1,200 changed lines, never dropping a file, so each reviewer can read its share end to end (unmeasured)

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark; no idea covers how change size and mix affect review detection
- 2026-11-16 b65: refined with the AI-authored pull request trust survey; statement unchanged
- 2026-11-17 f-b65: survey line removed (verifier b65, log 10086): a measured survey percentage is not an Implementations line, and a trust cue is not review detection, so it is not stored as a finding here either; statement unchanged
- 2026-11-17 b128: refined with the gh-stack repo study; statement unchanged
- 2026-11-18 b143: refined with the nanoclaw repo study; statement unchanged
- 2026-11-18 b161: refined with the SubmitQueue repo note; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/8 (sources/owner/2026-11-26-walkthrough-verification-8-dividing-and-routing-work.md); reviewer-accepted wording (review/verification-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/8 (review/verification-8-metadata-2026-11-26.json): relation why (to small-shards-localize-failures)
