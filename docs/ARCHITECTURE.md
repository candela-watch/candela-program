# CANDELA Pipeline — Architecture

High-level view of the measuring system. Component source is published progressively as it stabilizes (see README roadmap). This document describes what runs, in what order, and why.

```
        ┌─────────────────────────────────────────────────────┐
        │                     THE WATCH                       │
        │              (continuous, 24/7 loop)                │
        └─────────────────────────────────────────────────────┘

  MAST PUBLIC ARCHIVE
  (TESS FFI / SPOC / QLP light curves)
          │
          ▼
  ┌───────────────┐    ┌───────────────┐    ┌───────────────┐
  │   INGEST      │───▶│   DETREND     │───▶│  BLS SEARCH   │
  │ fetch + cache │    │ flatten, gap  │    │ P = 0.5–15 d  │
  │ per target    │    │ handling      │    │ 25k freqs     │
  └───────────────┘    └───────────────┘    └───────┬───────┘
                                                    │ signal?
                                                    ▼
                                          ┌───────────────────┐
                                          │   VETTING SUITE   │
                                          │ xmatch · odd/even │
                                          │ secondary · centr │
                                          │ v-shape           │
                                          └─────────┬─────────┘
                                              survivors only
                                                    ▼
                                          ┌───────────────────┐
                                          │  CANDIDATE DOSSIER│
                                          │ plots, stats, raw │
                                          │ data links        │
                                          └─────────┬─────────┘
                                                    ▼
                                          ┌───────────────────┐
                                          │  CTOI SUBMISSION  │
                                          │  ExoFOP-TESS      │
                                          └───────────────────┘
```

## Stages

### Ingest
Light curves are pulled from MAST per target (TIC ID), cached locally per sector. Only public data products are used; anyone can fetch the same files for the same targets.

### Detrend
Stellar variability and instrument systematics are removed (windowed flattening) while preserving transit-scale features. Data gaps around momentum dumps are masked.

### BLS search
Box Least Squares periodogram across 0.5–15 day periods. Signals below the noise-floor threshold end the run for that target: verdict `NO PERIODIC SIGNAL`.

### Vetting suite
Each surviving signal is attacked, not defended. See [VETTING.md](VETTING.md) for per-test detail. Most signals die here. That is the point.

### Dossier and submission
A candidate that survives all tests gets a public dossier (light curve, per-test results, raw data references) and is filed as a Community TOI on ExoFOP-TESS, entering the standard review path of the TESS mission community.

## Funding path

```
market volume → creator fees → fee wallet → compute → targets/night
```

The fee wallet address and its outflows are public. Throughput (targets per night) scales with available compute and is visible on the live console at candela.watch.
