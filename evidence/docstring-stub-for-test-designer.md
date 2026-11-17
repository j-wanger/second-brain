---
name: "Give a test designer stubs: signature and docstring, body removed"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Give a test designer each function as a stub, signature and docstring kept and body removed, so it has intent and interface but never the code.

## Sources
- notes/items/gh-commit-0-commit0.md: the benchmark's stub format, proposed by the note as a test-designer input (unmeasured)
- notes/items/gh-microsoft-intent-formalization.md: FSE'24 postcondition prompts give stub and docstring, with or without reference code
- notes/items/gh-oraios-serena.md: Serena's symbol overview with no bodies plus hover info is a deterministic interface-only view; compiler-emitted declarations give the same for small modules
- notes/items/gh-huangd1999-agentcoder.md: AgentCoder's test designer sees only the signature and docstring, never the code
- notes/items/gh-microsoft-multilspy.md: a language server's documentSymbol plus hover dump of a module's exports gives signatures and doc comments without bodies, derived from code (unmeasured)

## History
- 2026-11-16 b14: created from Commit0
- 2026-11-16 b28: Sources line added, from intent-formalization
- 2026-11-16 b28: Sources line added, from Pynguin (a leak route)
- 2026-11-16 f-b28: Pynguin Sources line removed (verifier b28, log 3662): it names a route by which code-blindness breaks, not support for the stub technique; moved to checker-sees-intent-not-code as a counted line
- 2026-11-16 b53: Sources line from Serena
- 2026-11-17 b70: Sources line added, from the AgentCoder repo
- 2026-11-17 b71: Sources line added, from multilspy
