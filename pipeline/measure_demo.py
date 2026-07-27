#!/usr/bin/env python3
"""
CANDELA — measure_demo.py

Minimal, honest, runnable slice of the CANDELA pipeline:
downloads a real TESS light curve from the public MAST archive
and runs a Box Least Squares (BLS) transit search on it.

This is the same core operation our agent performs continuously,
reduced to a single target so anyone can verify the method.

Usage:
    python measure_demo.py --tic 261136679
    (pi Mensae — known transiting planet, expected period ~6.27 d)

Requirements:
    pip install lightkurve numpy
"""

import argparse
import sys

import numpy as np

try:
    import lightkurve as lk
except ImportError:
    sys.exit("lightkurve not installed. Run: pip install -r requirements.txt")


def main() -> None:
    ap = argparse.ArgumentParser(description="CANDELA single-target transit search demo")
    ap.add_argument("--tic", required=True, help="TIC ID, e.g. 261136679")
    ap.add_argument("--pmin", type=float, default=0.5, help="min period (days)")
    ap.add_argument("--pmax", type=float, default=15.0, help="max period (days)")
    args = ap.parse_args()

    tic = args.tic.replace("TIC", "").strip()
    print(f"[MEAS] querying MAST for TIC {tic} ...")

    search = lk.search_lightcurve(f"TIC {tic}", mission="TESS")
    if len(search) == 0:
        sys.exit(f"[FAIL] no TESS light curve found for TIC {tic}")

    print(f"[MEAS] {len(search)} products found, downloading first ...")
    lc = search[0].download()
    if lc is None:
        sys.exit("[FAIL] download failed")

    lc = lc.remove_nans().normalize()
    flat = lc.flatten(window_length=401)
    print(f"[MEAS] {len(flat)} cadences after detrending")

    print(f"[BLS ] searching periods {args.pmin}–{args.pmax} d ...")
    periods = np.arange(args.pmin, args.pmax, 0.001)
    bls = flat.to_periodogram(method="bls", period=periods)

    period = bls.period_at_max_power.value
    t0 = bls.transit_time_at_max_power.value
    depth = bls.depth_at_max_power
    try:
        depth_val = float(depth)
    except Exception:
        depth_val = float(np.asarray(depth).ravel()[0])

    print("")
    print("=" * 52)
    print(f"  TIC {tic} — BLS RESULT")
    print(f"  period : {period:.4f} d")
    print(f"  t0     : {t0:.4f} (BTJD)")
    print(f"  depth  : {depth_val * 100:.3f} %")
    print(f"  power  : {float(bls.max_power):.2f}")
    print("=" * 52)
    print("")
    print("A repeating dip is a candidate, not a planet.")
    print("Vetting decides: odd/even depth, secondary eclipse,")
    print("centroid shift, catalog cross-match. See docs/VETTING.md")


if __name__ == "__main__":
    main()
