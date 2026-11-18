---
name: A one-run pilot found the code-only arm cheaper at equal pass
status: dropped
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence+}
---
On 12 artifact tasks with one run each, the code-only arm passed 12/12 like the native arm with 30.2% fewer turns and 38.2% lower cost.

## Sources
- sources/repos/hyang0129__onlycodes.md: README seed-v1 pilot; the repo marks this framing superseded by the 3-seed results

## History
- 2026-11-17 b131: created from the onlycodes repo study
- 2026-11-18 f-b131: dropped (verifier b131, log 18171): the same study's 12-task one-run pilot, which its authors mark superseded by the 3-seed results, added a second evidence+ for a reading they withdrew; kept as a clause on code-only-tool-cost-sign-flipped's Sources line
