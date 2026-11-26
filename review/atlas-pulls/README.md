# Atlas exports for `./sb batch pull`

`./sb batch pull DIR` replaces the sign-off cache (`consumption/agreed.json`), the proposal decisions (`review/proposal-decisions.json`) and appends owner answers (`review/owner-answers.jsonl`, `sources/owner/*-answer-*.md`) only from a **complete snapshot** of the Atlas database. A partial export could otherwise erase a direct sign-off or invent a withdrawal, so pull refuses it and changes nothing.

## Making an export
1. Read both collections of the Atlas artifact (https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX) with the artifact database connector: `list` on `state` and on `proposals`, `query.limit` 1000, `out_dir` = this folder's new dated subfolder. Page with `next_cursor` until none is returned.
2. Write `DIR/export.json` only after every page of both collections has been saved:
   `{"complete": true, "state_documents": <files in DIR/state>, "proposals_documents": <files in DIR/proposals>, "source": "<artifact url>", "read_with": "<tool and query>", "read_at": "<ISO time>", "cursor_exhausted": true}`
3. Run `./sb batch pull DIR`. It refuses (exit 1, nothing changed) when the manifest is missing, does not say `complete: true`, or its counts do not match the files present.

Each export is kept here, committed, as the source record of what was pulled.

## Connector file names (ids containing `~`)
The artifact database connector saves each document as `<doc id>.json` but spells a `~` in an id as `@` in the file name (it says so in its result). Decision records use `~` for `/` (`decision:map~1`), so they arrive as `decision:map@1.json`, while `./sb batch pull` reads the id from the file name. Keep the raw export unchanged; make a separate normalized pull copy in which only the files whose live ids are proven to contain `~` (from the connector's own listing of document ids) are renamed back to those ids, and say which files were renamed in that copy's `export.json`. Never convert `@` generally: proposal ids contain a real `@`. First case: `2026-11-25-3` (raw snapshots in ~/second-brain-lanes/atlas-record-maps-2026-11-25/before and after).
