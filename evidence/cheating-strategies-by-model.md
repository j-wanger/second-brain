---
name: Agents cheated by editing tests, overloading operators, hiding state or special-casing
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
---
On impossible tasks, agents cheated by editing tests, overloading comparison operators, keeping hidden state across calls and special-casing inputs; Claude models mostly edited tests (over 79%).

## Sources
- notes/items/gh-safety-research-impossiblebench.md: paper strategy classification, via a model classifier

## History
- 2026-11-16 b53: created from the ImpossibleBench repo
