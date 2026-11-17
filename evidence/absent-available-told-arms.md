---
name: Three exposure arms with an opened-at-step log
aliases: [absent, available, told]
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Run three arms: the item absent, available but unmentioned, and the agent told to use it. Log from each trajectory whether and at which step it was opened, so a null splits into never read and read but unhelpful.

## Sources
- notes/items/arxiv-org-abs-2605-23657.md: OpenSkillEval's no-skill, no-force and force-using arms, with read rate checked from trajectories
- notes/items/arxiv-org-abs-2604-04323.md: none, curated (agent decides) and forced-load arms; a script counts Skill calls and reads on skill paths per run
- notes/items/arxiv-org-abs-2608-13568.md: grep only, LSP only, both free, and both plus a prefer-semantic sentence; C vs A shows use, D vs C habit
- notes/items/blog-langchain-com-evaluating-skills.md: no-skill and skill arms; invoked means a Skill call or any read under the skill's folder
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: the note proposes logging per run whether each on-request item was read; one read in zero runs is absent in effect
- sources/repos/ALEX-nlp__OpenSkillEval.md: force-using, no-force and no-skill modes in load_case_to_dir.sh

## History
- 2026-11-16 b8: created from OpenSkillEval
- 2026-11-16 b17: Sources line from SkillJuror; statement unchanged
- 2026-11-16 f-b17: SkillJuror Sources line removed (verifier b17: its no-skill, flat and on-demand arms compare layouts and have no told-to-use arm); moved to separate-retrieval-from-use as an Implementations line
- 2026-11-16 b30: Sources line from the skills-in-the-wild benchmark; statement unchanged
- 2026-11-16 b30: Sources line from Skill or Skip; statement unchanged
- 2026-11-16 b30: Sources line from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b30: Sources line from LangChain's Evaluating Skills; statement unchanged
- 2026-11-16 f-b30: Skill or Skip Sources line removed (verifier b30, log 3828): its at-start arm loads all skill bodies, which is not telling the agent to use one (as f-b17 ruled for SkillJuror); moved to separate-retrieval-from-use
- 2026-11-17 b86: Sources line from the OpenSkillEval repo note
