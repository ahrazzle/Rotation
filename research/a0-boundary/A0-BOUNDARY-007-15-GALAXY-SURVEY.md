# A0-BOUNDARY-007 — 15-Galaxy Rotation-Curve Survey

**Project:** enuminous/Rotation  
**Run date:** 2026-12-26  
**Status:** Exploratory per-galaxy fits completed; cross-validation and nuisance profiling not performed.

## Executive summary

Fifteen supplied SPARC-format rotation-curve files were parsed and fitted independently: **333 radial measurements across 15 galaxies**. For each galaxy, the simple, standard, and Zhao–Famaey (ZF) algebraic MOND interpolation families were fitted independently using the acceleration construction and weighted log-acceleration residuals in the repository's A0-BOUNDARY pilot.

Under fixed stellar mass-to-light assumptions (disk 0.5, bulge 0.7), the simple-family best-fit characteristic acceleration spans **2.141e-12 to 3.693e-10 m/s²**, with median **8.658e-11 m/s²**. The median unweighted log10 RMS residual is **0.105 dex**. These are independent per-galaxy estimates, not a shared/global estimate of a0.

The ZF exponent reached a parameter boundary in **7 of 15 galaxies** (four at the upper bound and three at the lower bound). This boundary pile-up indicates weak identification of the ZF shape parameter in this small, fixed-assumption survey. It is not evidence that a boundary value is physically preferred.

## Per-galaxy results

| Galaxy | N points | Simple a0 (m/s²) | Simple RMS (dex) | Standard a0 (m/s²) | Standard RMS (dex) | ZF a0 (m/s²) | ZF n |
|---|---:|---:|---:|---:|---:|---:|---:|
| CamB | 9 | 2.141e-12 | 0.363 | 5.426e-12 | 0.362 | 7.131e-12 | 4.000 |
| UGC08837 | 8 | 1.920e-11 | 0.189 | 3.074e-11 | 0.200 | 1.000e-12 | 0.373 |
| UGC09133 | 68 | 8.743e-11 | 0.070 | 1.251e-10 | 0.094 | 6.819e-11 | 0.812 |
| UGC09992 | 5 | 2.007e-11 | 0.113 | 3.207e-11 | 0.123 | 1.000e-12 | 0.367 |
| UGC10310 | 7 | 8.662e-11 | 0.080 | 1.136e-10 | 0.082 | 1.000e-12 | 0.258 |
| UGC11455 | 36 | 9.047e-11 | 0.118 | 1.693e-10 | 0.110 | 1.327e-10 | 1.384 |
| UGC11557 | 12 | 8.703e-12 | 0.434 | 2.356e-11 | 0.428 | 3.280e-11 | 4.000 |
| UGC11820 | 10 | 6.629e-11 | 0.143 | 8.253e-11 | 0.154 | 8.566e-12 | 0.367 |
| UGC11914 | 65 | 3.693e-10 | 0.044 | 7.535e-10 | 0.065 | 1.285e-11 | 0.405 |
| UGC12506 | 31 | 2.286e-10 | 0.183 | 3.033e-10 | 0.193 | 2.140e-12 | 0.250 |
| UGC12632 | 15 | 8.658e-11 | 0.089 | 1.062e-10 | 0.090 | 1.291e-12 | 0.250 |
| UGC12732 | 16 | 1.078e-10 | 0.083 | 1.296e-10 | 0.085 | 1.924e-12 | 0.250 |
| UGCA281 | 7 | 6.891e-11 | 0.028 | 9.617e-11 | 0.030 | 7.430e-11 | 1.093 |
| UGCA442 | 8 | 1.140e-10 | 0.076 | 1.321e-10 | 0.068 | 1.336e-10 | 4.000 |
| UGCA444 | 36 | 5.635e-11 | 0.105 | 7.225e-11 | 0.093 | 7.444e-11 | 4.000 |

## Methods

- Inputs: the 15 user-supplied `*_rotmod.dat` files listed in the accompanying input manifest.
- Accepted rows: R > 0, Vobs > 0, and errV > 0; additionally positive baryonic circular-speed-squared.
- Baryonic speed-squared: Vgas|Vgas| + 0.5 Vdisk² + 0.7 Vbul².
- gbar = Vbar²/R and gobs = Vobs²/R, converted from kpc and km/s to SI.
- Error scale: sigma_logg = max((2 errV/Vobs)/ln(10), 0.015).
- Fits minimize weighted residuals in log10(g), using SciPy least_squares.
- a0 bounds: 10^-12 to 10^-8 m/s². ZF n bounds: 0.25 to 4.0.
- Simple and standard interpolation families use analytic inverses. ZF solves mu_n(y)y = gbar/a0 numerically for each point.
- RMS in the table is the unweighted root-mean-square of log10 acceleration residuals; the optimizer itself uses the stated observational-error weights.

## Input manifest and integrity

SHA-256 hashes and accepted point counts are included in `A0-BOUNDARY-007-input-manifest.json`. The files were supplied directly in this conversation; hashes identify the exact bytes analyzed.

## Interpretation and limitations

1. **This is not a universal-a0 test.** Each galaxy has its own independently fitted a0. Variation can reflect measurement uncertainty, distance/inclination systematics, stellar mass-to-light assumptions, gas treatment, selection effects, or model inadequacy.
2. **No nuisance profiling:** disk/bulge mass-to-light ratios, distances, inclinations, and correlated uncertainties were not profiled.
3. **No full modified-gravity field solution:** these are algebraic interpolation fits, not AQUAL or QUMOND field-equation solutions.
4. **No cross-validation:** the survey has not run the five-fold galaxy-blocked held-out comparison described in A0-003.
5. **Small samples:** several galaxies have fewer than ten accepted radial points.
6. **Model-selection caution:** per-galaxy in-sample residuals do not establish that a more flexible family generalizes better.

## Disposition

- Input parsing and integrity manifest: **PASS**
- Fifteen independent per-galaxy fits: **PASS**
- Shared/global a0 inference: **NOT RUN**
- Galaxy-blocked cross-validation: **NOT RUN**
- Mass-to-light and nuisance profiling: **NOT RUN**
- Physical conclusion about MOND or EFMW: **UNRESOLVED**

## Reproducibility

The fit definitions and parameter bounds follow `research/a0-boundary/a0_sparc_pilot.py`. This survey applies the pilot's preparation and fitting definitions to individual supplied files rather than the full-archive workflow. A future extension should add a command-line multi-file mode, nuisance profiling, and galaxy-blocked validation.
