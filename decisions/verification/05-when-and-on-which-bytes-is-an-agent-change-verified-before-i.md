---
id: verification/5
theme: verification
question: When, and on which bytes, is an agent change verified before it lands?
principle: Test each agent change before it merges, on the committed bytes, and bind every verdict to a hash of what it checked, voiding it on any later write.
check: 'Inspect CI, merge and release settings. PASS: required checks run on the committed content and must pass before merge; each review and test verdict records the commit SHA or content hash it judged, and the gate refuses to land when the head differs (for example a match-head-commit flag or compare-and-swap); a failing check is routed to the authoring agent''s session, or reopens its unit with the failure log if that session ended; or, where tests run after merge, a recorded merge-rate reason and an automated bisect-and-revert path exist. PARTIAL: verdicts record the SHA but the gate does not compare it, passes are reused across changes with no stated bound, or failures go to a shared queue. GAP: verdicts carry no hash, tests run on the working tree, or tests run only after merge with no stated reason and no bisect or revert path.'
status: proposed
ideas:
- bind-check-to-hash
- merge-gate-placement-by-merge-rate
loose: []
from:
- verification/6
- verification/8
audit: passes
---
**Default:** Test each agent change before it merges, on the committed bytes, and bind every verdict to a hash of what it checked, voiding it on any later write. The merge or release gate rechecks that hash and refuses a changed head; a matching hash does not authorise use by itself, since a failed check still stops later steps. Route a failure to the authoring agent while it holds its context; if its session has ended, reopen that unit for a fresh session carrying the failure per [decision: "How does long or failed work keep its progress?"]. This gate is the reviewed exit from the sandbox: the no-host-execution rule in [decision: "How is the agent contained during a run instead of approving each action?"] covers unreviewed copy-out (hooks, scripts), not a change that passed here.
**Why:** A pre-merge failure returns while the writing agent still holds its context, though some failures passed pre-merge and showed only on main, so it is not a guarantee. Pre-push tools that tested the working tree let a bad pushed branch through, and a review loop whose fixes nobody re-reviewed shipped an unreviewed revision.
**Changes when:** Merge volume makes a global pre-merge lock serialize work, or main moves so often that re-review on every move stalls landing: one company at over 30,000 merges a day tests after merge and before deploy with automated bisect and revert (no red-main rate reported; reliance on bisect and revert inferred), and Chromium reuses a pass across trivial rebases within 800 commits or 24 hours (unmeasured), accepting merge-skew risk. There, reuse a pass only when base, config, toolchain and tree hashes all match or within such a stated bound.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
