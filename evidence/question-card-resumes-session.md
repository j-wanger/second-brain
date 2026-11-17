---
name: Park an agent's question as a card; the answer resumes the session
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
When an agent round needs a person, end the round and record the question as a card while no process waits; the person's later answer resumes the same session from its recorded state.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: kernel and worker; each event starts one round that exits, and a person is pinged only for a decision
- notes/items/gh-cyrusagents-cyrus.md: AskUserQuestionHandler.ts turns a question into a tracker select signal, one at a time, and resumes on the answer webhook
- sources/repos/KKKKhazix__agent-autoloop.md: worker/contract.ts tells the agent not to wait but to put the question in its receipt; the answer resumes the session, which first re-checks current facts

## History
- 2026-11-16 b37: created from agent-autoloop
- 2026-11-16 b45: Sources line from the Cyrus study
- 2026-11-17 b97: Sources line from the agent-autoloop repo study
