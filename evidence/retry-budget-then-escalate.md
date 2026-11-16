---
name: Give an agent a fixed queue retry budget, then escalate with evidence
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
An agent gets a fixed number of merge-queue entries for one change, such as two; after that the change goes to a human with the failure evidence attached.

## Sources
- notes/items/tianpan-co-blog-2026-07-02-the-merge-queue-is-the-new-bottleneck.md: the post's agent retry budget; unmeasured

## History
- 2026-11-16 b40: created from Tian Pan's merge-queue post
