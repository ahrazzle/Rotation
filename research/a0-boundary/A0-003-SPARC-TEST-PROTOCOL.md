# A0-003 — SPARC test protocol and reproducibility gate

**Disposition:** PASS for dataset schema and test design; UNRESOLVED for execution of the independent re-fit.

## 1. Source and data schema

The SPARC site describes a sample of 175 late-type galaxies and links Newtonian mass models and the RAR table. The public RAR table is titled “One Law to Rule Them All: The Radial Acceleration Relation of Galaxies.” Its columns are:

1. log10 baryonic acceleration;
2. uncertainty in log10 baryonic acceleration;
3. log10 observed acceleration;
4. uncertainty in log10 observed acceleration.

The table has no explicit galaxy identifier in its displayed four-column schema. Therefore it is not sufficient by itself for a galaxy-level bootstrap or leakage-free held-out-galaxy validation. The mass-model/rotation-curve files and galaxy table must be joined using documented source ordering or identifiers before those analyses.

## 2. Frozen analysis plan

### Primary estimand

Estimate global \(a_0\) and transition-shape parameters under a common likelihood. Distinguish point-level scatter from galaxy-to-galaxy heterogeneity.

### Data treatment

- Preserve original log-space measurements and reported uncertainties.
- Retain galaxy identifiers and radial ordering.
- Document all quality cuts before fitting.
- Keep distance, inclination and stellar mass-to-light ratio as nuisance parameters where the underlying data support them.
- Treat gas and stellar contributions consistently with the published mass models.
- Avoid random point-level train/test splits; split by galaxy.

### Models

Compare baryons-only, simple μ, standard μ, Zhao–Famaey n-family and the published RAR prescription. Add flexible curves only as penalized exploratory models.

### Validation

- Galaxy-blocked K-fold cross-validation.
- Galaxy-level bootstrap for uncertainty.
- Posterior predictive residual checks by acceleration regime, morphology, surface brightness and gas fraction.
- Sensitivity analysis for mass-to-light ratios, distance and inclination.
- Explicit out-of-domain checks using Solar-System and independent astrophysical constraints; these must not be mixed into the SPARC likelihood without a justified joint model.

## 3. Acceptance criteria

A candidate model passes the galaxy-scale gate only if:
- its parameterization and units are fixed before fitting;
- it improves held-out-galaxy predictive performance over the baseline;
- improvement survives galaxy-level bootstrap;
- residuals show no material structured trend with x or key galaxy properties;
- parameter uncertainty includes nuisance/systematic variation;
- all data and code provenance are recorded.

It passes a broader viability gate only after independent Solar-System, wide-binary, lensing and cluster constraints are evaluated.

## 4. Execution record

**Not executed in this pass:** full raw SPARC table acquisition, data join, model optimization, galaxy-blocked cross-validation, bootstrap, or independent reproduction of published numerical estimates.

The SPARC web page and raw RAR table were inspected; the RAR schema and sample description were confirmed. The execution environment could not download the complete raw data file. Accordingly, this report does not claim any newly calculated best-fit parameter, chi-square, residual scatter, or significance.

## 5. Next reproducibility gate

Archive:
- original raw files and checksums;
- retrieval date and citation;
- parser and data-join tests;
- environment lockfile;
- frozen model definitions and likelihood;
- random seeds;
- per-galaxy train/test assignments;
- fit logs, posterior samples and generated figures.

Only then mark numerical replication PASS.
