# Consumption layer

- Interface: Concept Atlas, https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX (built by `python3 build.py` from the store and review/hubs-v2.json; publish site/index.html to the same URL).
- Jake's read and agreed state lives in that page's database, collection `state`, one document per concept slug: `{state: read|agreed, statement, at}`. Agents read it with ArtifactData. `consumption/state.md` is superseded.
- Agreed holds only while the concept's current statement equals the stored `statement`; the page shows the word diff otherwise.
- `projects/`: how concepts apply to Jake's projects.
