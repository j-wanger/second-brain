---
name: Present agent work for review in layers
aliases: [progressive disclosure for review, summary first detail one step away]
kind: pattern
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: plans-open-top-down, type: overlaps, why: "shared: what a reader of agent output meets first; differs: that one orders a plan's text goal first, this one layers any review content so detail is one step away"}
  - {to: agent-text-stands-alone, type: overlaps, why: "shared: agent-written text a person reads; differs: that one governs text left in the repository, this one what a reviewer sees first and what is one step away"}
---
Present agent work for review in layers: the decision-relevant summary first and short, the full steps or trace one obvious step away, since full detail up front overloads the reader and a summary alone can hide errors.

## Implementations
- sources/web/nngroup-com-articles-progressive-disclosure.md: show a few of the most important options first and defer the rest, with an obvious way to the secondary level; not for interdependent steps (unmeasured)

## Notes
- All support is weak: one unmeasured practitioner guideline, one set of qualitative remarks, one observation. No study compared layered with flat review content.

## History
- 2026-11-24 b187: created in the b187 promotion pass from three independent web sources (NN/g, a CHI 2025 plan study, MSR 2026); closes holds log 23504 and 23380. plans-open-top-down may be a case of this one (owner to decide a parent link). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
