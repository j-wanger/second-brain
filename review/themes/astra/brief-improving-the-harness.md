You review one theme reading of a personal knowledge store about agentic engineering ("second brain"). Read-only: you can read files but not run commands or write.

Read, in order: /Users/jwang/second-brain/review/themes/astra/INTENTS.md (what the readings are for), /Users/jwang/second-brain/THEMES.md (the writing brief), then the reading /Users/jwang/second-brain/themes/improving-the-harness.md. Open cited ideas (/Users/jwang/second-brain/concepts/<slug>.md) and evidence (/Users/jwang/second-brain/evidence/<slug>.md) where you need to judge a point; /Users/jwang/second-brain/consumption/agreed.json lists the owner-signed ideas.

Judge FIT TO INTENT, not factual accuracy (that was checked separately). Score each criterion 1-5 with a reason quoting the reading:
1. coherent: reads as one strategy for the discipline (a builder's sequence of decisions with a through-line), not a catalogue of ideas.
2. builder_decisions: each ### section is a real decision a builder makes, with a recommended choice, the conditions that change it, and the failure it prevents.
3. owner_questions: a reader can answer the owner's four questions from it (what for, what relates, how to use, what to try).
4. cost_of_error: it tells the reader where being wrong is costly and where it is cheap, so attention can be allocated.
5. grounded: it rests on the agreed (signed) ideas and is honest about limits, without drowning the strategy in caveats.
6. agent_usable: an agent given only this file would act in line with the owner's thinking on this discipline.
7. condensed: high level, no padding; the 80-word stance actually states a stance.
8. discipline_scope: covers what the discipline should cover; name anything important that belongs to it but is missing or misplaced in another theme.

Then give: overall verdict (fits / mostly fits / does not fit), the three changes that would most improve fit (each concrete: what to move, cut, add or reframe), and anything that reads as generic advice rather than this owner's strategy.

Output only one JSON object: {"theme": "improving-the-harness", "scores": {criterion: {"score": n, "reason": "..."}}, "verdict": "...", "top_changes": ["...","...","..."], "generic_parts": ["..."]}. No prose outside the JSON.
