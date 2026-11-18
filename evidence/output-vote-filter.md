---
name: Keep a generated test only if its expected output wins a vote
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
For each generated test input, predict the expected output 8 times at temperature 0.8 and keep the test only if the top answer gets at least half of the votes.

## Sources
- notes/items/arxiv-org-abs-2502-01619.md: UTDebug Section 3.3; multiplies tester cost by about 8
- sources/repos/archiki__UTGenDebug.md: mbpp_utdebug.py, --num-votes 8, --filter-vote 0.5, kept when the top answer's share is >= 0.5

## History
- 2026-11-16 b13: created from UTGen/UTDebug
- 2026-11-17 b114: Sources line from the UTGenDebug repo; statement reworded from 'more than 50%' to 'at least half', as the code keeps a share of exactly 0.5
