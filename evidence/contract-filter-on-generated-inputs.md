---
name: Keep a generated input only if the contract-checked reference accepts it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Put the spec's input preconditions as contract assertions in the reference; keep a generated input only if the contract-checked reference runs without failing, so no test rejects a solution over an input the spec never allowed.

## Sources
- notes/items/gh-evalplus-evalplus.md: tools/humaneval/init_plus.py get_contract_and_ref, trusted_check_exec
- sources/repos/evalplus__evalplus.md: chatgpt_gen.py asks for complex, corner-case and difficult inputs, then type-aware mutation; a new input joins the seed pool only if trusted_check_exec passes the contract

## History
- 2026-11-16 b27: created from EvalPlus
- 2026-11-17 b124: Sources line from the EvalPlus repo study
