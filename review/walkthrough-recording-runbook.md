# Walkthrough theme closeout: publish, then record the owner's decision agreements

Authority: sources/owner/2026-11-25-walkthrough-recording-authorization.md. Record a decision only after the owner explicitly agreed it in the walkthrough (its owner source names the exact answer) and after the reviewer's final review of the exact decision text. Never record speculative or test agreements. First use: map/1 to map/3 (review/completion-checklist.md, 2026-11-26 entries).

## Steps
1. Preconditions: every decision of the theme has its owner source and audit passes with a reviewer receipt; the reviewer has signed off the exact final revision; working tree clean.
2. Build from a clean commit: ./sb build; site/index.html buildCommit must equal HEAD. Commit the site.
3. Publish to the same Atlas URL with capabilities omitted (carried forward). Read back the served file with the Artifact tool (path index.html, out_dir a fresh folder under ~/second-brain-lanes/<run>/served); check the local page is contained verbatim and note the served SHA-256.
4. Export before: list state and proposals (query.limit 1000, out_dir <run>/before), page until exhausted. Confirm no existing decision record for the theme's ids; flag any unexpected record instead of overwriting it. Compare with the last committed export.
5. Plan: uv run --with pyyaml python scripts/plan_decision_records.py <run>/served/index.html <run> <now ISO, ms, Z> <decision ids>. It derives each bundle from the served page's DATA with the page's own logic, cross-checks it with coverage.make_bundle at the served build, and writes record-decision_<id with ~>.json; it exits 1 and writes nothing on any mismatch. Confirm the item counts the reviewer expects.
6. Record: one ArtifactData batch of set writes on collection state, doc ids decision:<theme>~<n>, each from its planned file (new documents, so no if_version). Nothing else is written.
7. Export after (out_dir <run>/after). Verify: only the planned records added; every existing state and proposal document byte-identical; each new record equals its planned file; fingerprints recompute; bundle_problem none.
8. Pull: copy the after export to review/atlas-pulls/<date>-<n>/, rename only the files whose live ids contain '~' (the connector spells '~' as '@' in file names; see review/atlas-pulls/README.md), write export.json with the counts, the rename and the run folder, then ./sb batch pull that folder. Check decision_state agreed and every bundled item effective agreed.
9. Record the receipt in review/completion-checklist.md (records, fingerprints, decision revs, item counts, served SHA-256, build, snapshot paths, pull commit) and hand it to the reviewer. HANDOFF.md is the reviewer's.
