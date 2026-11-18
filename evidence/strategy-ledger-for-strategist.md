---
name: Show the strategist a ledger of past strategies and why they failed
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Give the model proposing the next strategy the top-gain past strategies plus recent ones, each with its outcome, how many usable implementations it yielded and up to 3 compact failure reasons, and tell it not to restate any.

## Sources
- sources/repos/chchenhui__frugalevo.md: skydiscover/search/frugalevo/strategy.py; top-gain share is a third of the limit, failure reasons cut to 400 characters (unmeasured)

## History
- 2026-11-17 b118: created from the FrugalEvo repo
