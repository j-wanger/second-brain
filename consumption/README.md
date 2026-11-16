# Consumption layer

- Interface: Concept Atlas, https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX. `./sb build` writes site/index.html from the store; publish it to the same URL.
- Jake's read and agreed state lives in that page's database, collection `state`, one document per concept slug: `{state: read|agreed, statement, at}`. Only the owner can write it.
- `agreed.json` is a copy of that collection, pulled before each batch (ArtifactData list), so `./sb lint` can protect signed-off statements. The page database is the source; this file is a cache.
- Agreed holds only while the concept's current statement equals the stored `statement`; the page shows the word diff otherwise.
- `projects/`: how ideas apply to Jake's projects. `state.md` is superseded.
