---
name: Episodes that called a learner-built tool scored lower than those that read memory
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence-}
---
Episodes that called a tool built by a learning meta-agent scored 55-77% against 86-100% for episodes that read memory; a wrong branch inside such a tool is invisible to the agent that obeys it.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: mwm_core/sandbox.py comment, banking venue, block b4, measured once; observational, since episodes chose whether to call the tool; episode counts not given

## History
- 2026-11-17 b96: created from the Hermit repo's sandbox notes
- 2026-11-17 f-b96: verifier b96 (log 14033): evidence+ changed to evidence-: an induced tool did worse than induced prose memory (observational), a limit on the idea's 'or a verified tool' form, not support for 'raw sometimes wins'
