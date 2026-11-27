---
name: Plan how a many-site change will be shown complete
aliases: [zero-match check, completeness query]
kind: process
parent: grade-by-world-evidence
theme: verification
io: {input: a change spread over many sites, operation: "plan an inventory, search or structural check before implementation and run it at the end, with checks that kept behaviour survived", output: "completeness evidence, or the sites the check still finds"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
Applied to a change spread over many sites: finding every site is the hard part, so plan before implementation how completeness will be shown, by an inventory, search or structural check. A zero-result search proves only what it can detect.

## Implementations
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Batch Changes practice of a saved search that returns zero results when done; the transform is easy, finding and proving every site is hard (unmeasured)
- bound: notes/items/sourcegraph-com-blog-large-scale-code-changes.md: zero matches proves a token is gone, not that kept behaviour survived, and renames defeat it, so review and CI stay
- sources/repos/AlexITC__expense-tracker.md: the expense tracker's feature-parity reviewer searches beyond the diff for sibling surfaces of the same concept and flags any not updated, unless the omission is stated (unmeasured)

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post, as a child of grade-by-world-evidence (the query's result is world state, not the maker's report)
- 2026-11-16 b30: recall-ceiling-is-thoroughness (evidence+) attached from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b40: whole-graph-beat-per-symbol-deletion (evidence+) attached from Google's Sensenmann post; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/1 (review/verification-1-metadata-2026-11-26.json): io.operation; io.output
- 2026-11-26 p: owner accepted proposal completeness-query-before-work@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-1-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
