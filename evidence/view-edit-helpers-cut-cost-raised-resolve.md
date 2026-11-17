---
name: Stateless view and edit helpers cut cost and raised resolve
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
On 500 tasks over 3 runs, stateless small-model viewer and editor helpers raised resolve from 69.9% to 72.0% and cut cost from $243.7 to $200.1; edit success rose 93.4% to 96.9% and non-cached main input fell 34.5%.

## Sources
- notes/items/arxiv-org-abs-2604-26102.md: SWE-Edit Tables 1 and 6, SWE-Bench Verified, GPT-5 main agent; the baseline's 93.4% edit success is weak, so stronger models may leave less to win

## History
- 2026-11-16 b51: created from SWE-Edit
- 2026-11-16 m-b51: separate-solving-from-formatting attachment moved to answers-code-reads-go-through-typed-tools (that idea was dropped in f-b48; the b51 lane attached it after the drop)
