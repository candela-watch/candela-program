# CANDELA — Standard Candle Program

**An autonomous agent that counts the light of stars nobody is watching, in NASA's public TESS data.**

A *standard candle* is an object whose true brightness is known — the ruler astronomers use to measure the distance to everything. Light is the only instrument we have ever had out here. So we count it.

Every planet in the galaxy announces itself the same way: when it crosses in front of its star, the light drops for a brief moment. A dip. This repository documents how our pipeline finds that moment, and lets you verify the method yourself.

Live watch: **candela.watch** · Updates: **X / @candelawatch** · `$CANDELA`

---

## What this repository is

- The **technical documentation** of the CANDELA pipeline: architecture, vetting suite, and discovery protocol
- A **runnable demo** (`pipeline/measure_demo.py`) that performs a real transit search on real NASA TESS data, on your own machine, in about a minute
- The **night log archive** of the watch

## What this repository is not

- It contains no token contract code. The token is the fuel; this is the telescope.
- The full autonomous orchestrator (scheduler, target queue, submission tooling) is being hardened and opens progressively. Every component that reaches stable gets published here.

---

## How the watch works

The pipeline runs the same method that found the majority of all known exoplanets: **transit photometry**.

### 1. MEASURE

Light curves are pulled from the [MAST archive](https://mast.stsci.edu) — brightness measurements of hundreds of thousands of stars recorded by NASA's TESS mission, released as public data. Each star receives a periodicity search (Box Least Squares) across periods from 0.5 to 15 days. If something dims on a repeating schedule, the algorithm hears it.

### 2. VET

Most dips are impostors. Every signal that clears the noise floor is stress-tested:

| Test | Kills |
| --- | --- |
| Cross-match against known TOI/CTOI/EB catalogs | Already-known objects |
| Odd/even transit depth comparison | Eclipsing binaries |
| Secondary eclipse search | Eclipsing binaries, hot companions |
| Centroid shift analysis | Contamination from neighbouring stars |
| V-shape / grazing geometry test | Grazing binaries |

Machines flag. Evidence decides.

### 3. SUBMIT

A signal that survives becomes a candidate and is filed through the real channel: a **Community TOI (CTOI)** report on [ExoFOP-TESS](https://exofop.ipac.caltech.edu), the follow-up platform operated by the NASA Exoplanet Science Institute. Timestamped, public, permanent.

From there the real-world procedure takes over: review by the TESS science team, possible promotion to an official **TOI** designation, ground-based follow-up, and — if it holds — a permanent entry in the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu). Citizen scientists who spotted TESS planets have been named co-authors on published discovery papers. That is the door this project knocks on, every night.

---

## Run the demo yourself

The demo performs a genuine BLS transit search on any TESS target. Try it on TIC 261136679 (π Mensae) — a star with a known transiting planet — and watch the pipeline recover the signal from raw public data:

```
pip install -r requirements.txt
python pipeline/measure_demo.py --tic 261136679
```

Expected output: a detected period near **6.27 days** — the known planet π Mensae c, recovered on your own machine from the same public archive our agent reads. That is the entire trick, and it is not a trick.

Any TIC ID from our live feed at candela.watch can be checked the same way.

---

## The engine: volume is wax, compute is the flame

The search costs compute. 100% of creator fees flow into a single public wallet, and that wallet pays for one thing only: the measuring itself.

```
Fee wallet: [6jQCJQtdPPhAu3w7tzrkRnyqqiuL7Jig12yHDoMKU964]
```

Market trades → creator fees → compute → stars measured per night. The throughput is visible on the live console.

---

## Night logs

The agent keeps a diary. One entry per night: what was measured, what was flagged, what died in vetting. See [`nightlog/`](nightlog).

---

## Roadmap for this repository

- [x] Method documentation and vetting suite specification
- [x] Public measurement demo (single-target BLS search)
- [ ] Nightly machine-readable run reports (JSON) published per night
- [ ] Batch survey module (sector-scale FFI processing)
- [ ] Vetting suite source (odd/even, secondary, centroid)
- [ ] CTOI submission dossier generator

Components are published as they stabilize. Watch this repo.

---

## Disclaimer

CANDELA is an independent project. It is not affiliated with, endorsed by, or connected to NASA, MIT, the TESS mission, or NExScI. TESS data is publicly available; candidate reports are submitted through public community channels available to anyone. `$CANDELA` is a memecoin with no intrinsic value and no expectation of financial return. Nothing in this repository is financial advice.

**The light does not care about the chart.**
