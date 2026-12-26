# HOLDER-005 — Lensing and multi-scale constraint crosswalk

**Source revision:** `22ca6a1b8f97adf40b326c366404c118f7d6df00`  
**Disposition:** PASS — relevant multi-scale evidence classes mapped; UNRESOLVED — independent numerical reanalysis and shared likelihood.

## Question

What can galaxy rotation curves, weak lensing and larger-scale dynamics contribute to a test of universal cosmic rotation?

## Holder's scale ladder

The data-and-methods packet lists a broad observational set, including:
- SPARC rotation curves and mass models (175 catalogue galaxies; the primary quality-cut sample is reported as 153 galaxies and 3,168 points);
- Milky Way circular-speed measurements from Gaia DR3/APOGEE and a Jiao et al. cross-check;
- counter-rotating disks and stellar counter-rotators;
- weak-lensing RAR data;
- dwarf galaxies and LITTLE THINGS;
- galaxy clusters, Local Group turnaround and large-scale expansion datasets;
- Planck binned temperature data, DESI DR2 BAO and high-redshift rotation curves.

The formal status report states that the surviving switched galaxy law fits portions of the disk-galaxy data and some disk-galaxy weak-lensing results, but fails or is inadequate in several other regimes, including clusters, Local Group turnaround, cosmic expansion/structure growth and some very-low-acceleration systems. Those are the study's reported results, not independently reproduced here.

## What this contributes to Rotation

Galaxy-scale dynamics can constrain local force laws and baryonic mass models. Weak lensing can independently probe the projected gravitational potential and therefore help test whether a force-law fit is merely absorbing errors in visible-matter modelling. Multi-scale failures are important: a law that fits disk rotation curves but fails clusters or cosmology cannot be promoted to a universal gravity model without additional independently justified physics.

However, these observations are not automatically direct measurements of cosmic vorticity. A cosmic-rotation test needs observables sensitive to the antisymmetric projected derivative of a physical cosmological congruence, with nuisance effects and alternative anisotropic models controlled.

## External context: halo figure rotation is another distinct phenomenon

A 2026 study by Ash & Valluri reports that massive mergers can induce dark-matter halo figure tumbling in simulations, including transient and longer-lived pattern rotation. This is rotation of a halo's shape/figure, not a direct measurement of the vorticity of the cosmological matter congruence. It is useful as a ΛCDM astrophysical alternative when interpreting galaxy-scale directional or alignment signals.

Source: https://doi.org/10.3847/1538-4357/aea14d (Ash & Valluri 2026, ApJ 1009, 228; published 2026-09-30).

## Proposed comparative protocol

1. Freeze a common galaxy sample, quality cuts, baryonic mass model, distance/inclination nuisance model and covariance.
2. Fit the same galaxies under baryons-only, NFW, MOND/RAR, Holder's frozen switched law and any Monolithic local-rotation hypothesis that has a fully specified acceleration prediction.
3. Keep galaxy-level train/test splits and do not use test-set results to select model form or parameters.
4. For lensing, freeze the source redshift, lens selection, isolation/environment cuts, shear calibration and covariance; compare predicted lensing from the already-fitted rotation model without re-tuning.
5. Test cluster, Local Group and cosmological regimes separately rather than pooling them into a single score.
6. Report predictive residuals, calibration, nuisance sensitivity and model complexity, including all failed regimes.
7. Only then ask whether any surviving model makes an independent, distinctive prediction for cosmological congruence vorticity.

## Decision

**PASS** — the Holder programme provides a useful external multi-scale benchmark architecture.  
**UNRESOLVED** — no common-data refit or joint likelihood was run in this integration.  
**NOT_APPLICABLE** — galaxy rotation and weak lensing alone do not identify a universal vorticity tensor.

## Sources

- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/article/packets/03-data-and-methods.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/WHERE-WE-ARE-NOW-FORMAL.md
- https://doi.org/10.3847/1538-4357/aea14d
- https://github.com/enuminous/Rotation/blob/main/docs/COSMOLOGY.md
