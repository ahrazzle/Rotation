# A0-BOUNDARY — MOND acceleration transition research

**Status:** literature/protocol phase completed; exploratory 15-galaxy user-supplied rotation-curve survey executed (A0-BOUNDARY-007). Full archive cross-validation and nuisance profiling remain unrun.  
**Scope:** empirical behavior around the MOND acceleration scale, not a claim that MOND is established or that the boundary is a physical radius.

## Research question

Does the Newtonian-to-MOND transition have a universal acceleration scale and interpolation shape, or do galaxy-level systematics, environment, or regime-dependent effects produce structured departures?

## Six-part series

1. [A0-001 — Definitions and evidence map](A0-001-BOUNDARY-DEFINITIONS.md)
2. [A0-002 — Interpolation-function crosswalk](A0-002-INTERPOLATION-CROSSWALK.md)
3. [A0-003 — SPARC data and reproducible test protocol](A0-003-SPARC-TEST-PROTOCOL.md)
4. [A0-004 — Environment and universality](A0-004-ENVIRONMENT-UNIVERSALITY.md)
5. [A0-005 — Independent constraints](A0-005-INDEPENDENT-CONSTRAINTS.md)
6. [A0-006 — Monolithic/EFMW crosswalk and verdict](A0-006-MONOLITHIC-CROSSWALK.md)

## Executive findings

- The canonical scale is conventionally about **1.2 × 10⁻¹⁰ m s⁻²**, but fitted values depend on interpolation family and nuisance treatment.
- The transition is not a spatial edge. It is a regime in acceleration space.
- A 23 December 2026 accepted manuscript reports a joint Zhao–Famaey fit to all 175 SPARC galaxies with a gentler transition (n about 0.7–1), but its preferred simple fit conflicts with Solar-System limits and leaves a cluster mass shortfall. The authors report that nuisance profiling moves the preferred parameters substantially.
- A 2026 wide-binary quality-framework paper reports no MOND-like velocity enhancement in its cleanest Gaia DR3 sample; another high-quality 3D wide-binary study reports a boost interval compatible with some MOND models but insufficient precision to distinguish them. These results must be treated as a live empirical tension, not averaged into a false consensus.
- A separate 2026 SPARC analysis reports regime-dependent effective coupling and argues against a single universal interpolation exponent. This is a claim requiring independent replication.
- **No independent numerical re-fit was performed in this research pass.** The public SPARC RAR table was inspected and its schema verified, but the execution environment could not retrieve the full raw file. This repository therefore publishes the research synthesis, frozen protocol and code specification, not a new measurement.

## Status convention

- **PASS:** supported within the stated source or logical scope.
- **FAIL:** contradicted within the stated model/data claim.
- **UNRESOLVED:** requires independent data execution or additional evidence.
- **NOT_APPLICABLE:** not a test of the stated proposition.

## Primary data and literature

- SPARC portal and RAR data: https://astroweb.cwru.edu/SPARC/
- Lelli, McGaugh, Schombert & Pawlowski, “One Law to Rule Them All: The Radial Acceleration Relation of Galaxies,” RAR data table: https://astroweb.cwru.edu/SPARC/RAR.mrt
- Caillahua Mendoza (accepted manuscript online 2026-12-23), DOI: https://doi.org/10.1088/1402-4896/aed2ea
- Cookson et al. (2026), MNRAS 547, stag342, DOI: https://doi.org/10.1093/mnras/stag342
- “A regime-dependent constitutive exponent in SPARC rotation curves” (2026): https://doi.org/10.3389/fspas.2026.1890948
- High-quality 3D wide-binary study (2026): https://doi.org/10.3847/1538-4357/aec134

## Next execution gate

Acquire the full SPARC mass-model tables and galaxy identifiers, then run a galaxy-blocked bootstrap and held-out-galaxy comparison using a single frozen likelihood, explicit nuisance parameters and published interpolation families. Do not call the protocol an independent replication until the raw data, environment, code, seeds, outputs and checksums are archived.


## A0-007 — Executable SPARC pilot and run status

The fitting runner is [a0_sparc_pilot.py](a0_sparc_pilot.py). It reads the official Rotmod archive, constructs Newtonian baryonic and observed accelerations, fits simple/standard/Zhao–Famaey algebraic MOND response functions, and evaluates held-out galaxies using seeded K-fold splits.

**Full-archive run status:** NOT RUN. The Zenodo full archive was not acquired for this run. However, 15 individual SPARC-format galaxy files were supplied and fitted independently; see [A0-BOUNDARY-007 — 15-Galaxy Rotation-Curve Survey](A0-BOUNDARY-007-15-GALAXY-SURVEY.md) and its [input SHA-256 manifest](A0-BOUNDARY-007-input-manifest.json). The survey contains 333 accepted radial measurements and reports per-galaxy simple, standard, and Zhao–Famaey fits. It is exploratory: no shared/global a0 fit, galaxy-blocked cross-validation, or nuisance profiling was performed.

Important limitations of this pilot: fixed disk/bulge mass-to-light ratios (0.5 and 0.7), no distance/inclination profiling, no covariance model for correlated rotation-curve errors, and algebraic interpolation rather than a full AQUAL/QUMOND field solution. Treat it as an initial reproducible diagnostic, not the definitive A0-003 experiment. The runner records the downloaded archive SHA-256 in its JSON output.

Source archive: https://zenodo.org/records/16284118
Official SPARC project: https://astroweb.cwru.edu/SPARC/
