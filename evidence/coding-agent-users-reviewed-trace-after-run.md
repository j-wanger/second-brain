---
name: In one small VibeTrace study, coding-agent users mostly reviewed the run after completion, and a structured trace beat terminal output there
kind: finding
attached_to:
  - {to: show-agent-state-while-attended, as: evidence-}
---
In one small study of coding-agent runs, most participants reviewed execution after completion, not live; on recorded runs, an interactive trace view beat the agent's terminal output on comprehension and error-localization questions (95.0% vs 76.0%; 44.0 s vs 99.7 s).

## Sources
- sources/web/arxiv-2611-04466.md: authors' own system (VibeTrace); small sample; accuracy is multiple-choice questions on recorded traces, not live errors caught; the baseline is raw terminal output, so it compares trace structure with a log, not steps with silence

## History
- 2026-11-24 b189: created from the VibeTrace paper, against show-agent-state-while-attended
