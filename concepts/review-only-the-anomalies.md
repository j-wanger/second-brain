---
name: For cheap mass changes, a reliable check can clear the routine ones
aliases: [global approver, reviewer load]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: show-machine-fix-to-who-acts, type: overlaps, why: "shared: reviewer attention is the binding cost; differs: this one lets a reliable check clear in-coverage changes and routes exceptions to people, that one routes a suggested fix to those who must act on or assess it"}
  - {to: fixed-boundary-over-approvals, type: overlaps, why: "shared: people asked to approve at volume stop reading; differs: there a boundary replaces approval, here a reliable check clears in-coverage changes and a person reads the exceptions and uncertain cases"}
  - {to: deterministic-baseline-first, type: borrows_from, why: "the pattern check that clears expected changes is code, not judgment"}
---
When tools make many similar changes cheap, review capacity can constrain throughput. A reliable check can clear changes within its demonstrated coverage and route exceptions or uncertainty to review; reviewing every change stays allowed.

## Implementations
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: every removal batch carried the same full proof (three test runs, all scans, a fresh review, dozens of CI checks) for about -1,170 of 6.3 million test lines; the note keeps the deliberate fault only for safety lines (inferred, the case to avoid)
- notes/items/codeberg-org-mergiraf-mergiraf.md: a merge driver that resolves a conflict exits 0 and keeps its audit in a local cache neither reviewer nor CI sees, so its judgment never reaches review (the case to avoid, unmeasured)
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: Google's large-scale changes: one author can load hundreds of reviewers, so a global approver who knows the change's failure modes runs pattern tooling and reads only odd shards (unmeasured)
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: for each change ask what could go wrong and which check, automated or human, is the right one to catch it; a classifier sets zero to two human approvals (unmeasured)
- notes/items/anthropic-com-engineering-redesigning-source-control.md: approval rules tell comment-only changes from logic changes, so review effort follows the kind of change (unmeasured)
- notes/items/arxiv-org-abs-2610-21144.md: the survey authors warn that blanket extra checks on every agent-authored change waste effort (unmeasured)
- notes/items/gh-bloopai-vibe-kanban.md: Vibe Kanban's premise: engineers now spend most of their time planning and reviewing agents, so it speeds review over many parallel runs (unmeasured)
- notes/items/docs-github-com-en-repositories-working-with-files-managing-files-customizing-ho.md: hide a file from reviewers only when a deterministic regenerate-and-compare check owns it, so a hand edit still fails (unmeasured)
- +3 more like these: notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/gh-winnin-farol.md; sources/repos/OpenHands__extensions.md
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: routing shards to their local owners gave only a quick look (observed, no numbers)
- notes/items/gh-winnin-farol.md: farol tells the approver of agent-written, agent-reviewed code what the change reaches and which files to read first; must-check items (findings, contract breaks, unread code) need their own confirmation (unmeasured)
- sources/repos/OpenHands__extensions.md: each review ends with a LOW, MEDIUM or HIGH risk tier and HIGH blocks automatic merge and names the human expertise needed; a model, not code, assigns the tier (unmeasured)

## History
- 2026-11-16 b32: created from the Google SWE book ch. 22; no idea covered review load from cheap mass changes; anomaly-only-global-approver also attached here as technique
- 2026-11-16 b38: refined with the test-audit ledger; statement unchanged
- 2026-11-16 b43: refined with the Claude Code team's code review post; reverts-fell-as-agent-prs-doubled attached; statement unchanged
- 2026-11-16 b50: refined with MetaMateCR; patch-shown-to-reviewers-slowed-review (evidence+) and show-fix-only-after-checks-pass (technique) attached; statement unchanged
- 2026-11-16 f-b50: MetaMateCR line moved to the new idea show-machine-fix-to-who-acts, overlaps relation added (verifier b50, log 7419); statement unchanged
- 2026-11-16 b64: refined with Anthropic's source-control post; statement unchanged
- 2026-11-16 b65: refined with the AI-authored pull request trust survey; statement unchanged
- 2026-11-16 b66: refined with Vibe Kanban; statement unchanged
- 2026-11-17 f-b65: 2610-21144 line keeps only the authors' warning (verifier b65, log 10091): 'block only on material problems' was the owner's ruling, not the source's; statement unchanged
- 2026-11-17 b82: refined with the GitHub linguist-generated docs study; tag-generated-paths-for-git (technique) and collapsed-lockfile-hid-lines (evidence+) attached; statement unchanged
- 2026-11-17 b83: human-review-comments-beside-bot (evidence+) attached from the Beko case study; statement unchanged
- 2026-11-17 b84: refined with mergiraf; statement unchanged
- 2026-11-17 b85: refined with farol; rank-review-by-static-reach (technique) attached; statement unchanged
- 2026-11-17 f-b83: human-review-comments-beside-bot dropped (verifier b83, log 12731); statement unchanged
- 2026-11-17 b101: refined with the OpenHands code-review skill; statement unchanged
- 2026-11-18 b142: refined with the instant-factory repo; statement unchanged
- 2026-11-18 f-b142: verifier b142 (log 19295): instant-factory line moved to cap-parallel-agents-at-the-constraint; its claim is throughput bounded by CI, not human review of patterned changes; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/8 (review/verification-8-metadata-2026-11-26.json): relation why (to show-machine-fix-to-who-acts); relation why (to fixed-boundary-over-approvals)
- 2026-11-26 p: owner accepted proposal review-only-the-anomalies@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-8-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
- 2026-11-27 review-surface closeout: relation why (to show-machine-fix-to-who-acts) revised per review-surface/2 (sources/owner/2026-11-27-walkthrough-review-surface-2-presentation-and-roles.md; review/review-surface-2-metadata-2026-11-27.json); Atlas recording at the review-surface theme closeout.
