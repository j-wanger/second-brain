This code draws a blinded sample of text units from many builds' segmented contexts so that human or model labellers can label them and inter-rater agreement (kappa) can be measured before the label shares are interpreted. `drawSample` first guarantees per-function and per-tier minimum picks, then fills up to `n` units round-robin across rule tiers; the draw is deterministic for a given seed. Unit ids are strings derived from their build and part.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`apps/bench/lib/catch-stats.mjs` lines 30-34

```js
/** Deterministic seeded sample: order by sha256(seed|id), take k. */
export function seededSample(ids, k, seed) {
	const h = (id) => crypto.createHash("sha256").update(`${seed}|${id}`).digest("hex");
	return [...ids].sort((x, y) => (h(x) < h(y) ? -1 : h(x) > h(y) ? 1 : 0)).slice(0, k).sort();
}
```

`apps/bench/lib/anatomy-measures.mjs` lines 78-91

```js
/** Minima are selected first, then round-robin within rule tiers; seed order is imported. */
export function drawSample(contexts, { seed, n = SAMPLE_SIZE } = {}) {
 if (typeof seed !== "string" || !seed || !Number.isSafeInteger(n) || n < 1) throw new Error("invalid sample options");
 const units = flat(contexts).map(({ s }) => s).filter((s) => s.kind === "unit"), selected = new Set();
 for (const label of FUNCTIONS) for (const id of seededSample(units.filter((s) => s.label === label).map((s) => s.id), SAMPLE_MIN_FUNCTION, seed)) selected.add(id);
 for (const tier of RULE_TIERS) for (const id of seededSample(units.filter((s) => s.tier === tier).map((s) => s.id), SAMPLE_MIN_TIER, seed)) selected.add(id);
 const strata = RULE_TIERS.map((tier) => seededSample(units.filter((s) => s.tier === tier && !selected.has(s.id)).map((s) => s.id), units.length, seed));
 let added = true;
 while (selected.size < n && added) {
  added = false;
  for (const stratum of strata) if (stratum.length && selected.size < n) { selected.add(stratum.shift()); added = true; }
 }
 return units.filter((s) => selected.has(s.id)).sort((a, b) => a.id.localeCompare(b.id)).map((s) => ({ id: s.id, text: s.text }));
}
```
