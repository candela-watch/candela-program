# CANDELA — Vetting Suite Specification

A repeating dip is a candidate, not a planet. Most periodic signals in any transit survey are impostors. The vetting suite exists to kill them before they reach the record. Every test below is standard practice in the exoplanet community; we did not invent them, we run them relentlessly.

## Test 1 — Catalog cross-match

**Kills: already-known objects.**

The signal's coordinates and period are checked against known TOI and CTOI lists and eclipsing-binary catalogs. If the object is already known, the run ends. We look for worlds no one has seen, not worlds with existing paperwork.

## Test 2 — Odd/even depth comparison

**Kills: eclipsing binaries at twice the true period.**

A common impostor: two stars eclipsing each other, detected at half their orbital period, so "transits" alternate between primary and secondary eclipses. If odd-numbered and even-numbered transit depths differ significantly (Δ measured in σ), the signal is a binary. Verdict: `REJECTED — ECLIPSING BINARY`.

## Test 3 — Secondary eclipse search

**Kills: binaries and self-luminous companions.**

A planet contributes essentially no light; a stellar companion does. A detectable dip at phase 0.5 (the companion passing behind the star) betrays a binary system.

## Test 4 — Centroid shift analysis

**Kills: contamination from neighbouring stars.**

TESS pixels are large (~21 arcsec). A deep eclipse on a faint neighbour can bleed into the target's aperture and mimic a shallow transit. If the image centroid moves during transit, the signal belongs to the neighbour, not the target. Verdict: `REJECTED — CENTROID OFFSET`.

## Test 5 — V-shape / grazing geometry

**Kills: grazing eclipsing binaries.**

Planetary transits tend to be flat-bottomed (the planet is fully inside the stellar disk). Sharp V-shaped events indicate grazing stellar eclipses. Borderline cases are retained but flagged.

## Outcome ladder

```
NO PERIODIC SIGNAL      most targets: quiet stars, honest silence
REJECTED (EB)           odd/even or secondary failed
REJECTED (CENTROID)     contamination from a neighbour
SIGNAL RETAINED         survived everything → vetting queue → dossier → CTOI
```

A retained signal is still not a discovery. It is the beginning of the real procedure: ExoFOP-TESS submission, community review, possible TOI promotion, ground-based follow-up. Months, sometimes longer. We wait in public.
