# A0-004 — Environment and universality

**Disposition:** UNRESOLVED. There is published evidence both for and against a universal one-parameter transition; independent reanalysis is required.

## 1. The universality problem

A single universal \(a_0\) and interpolation shape are economical hypotheses. They should be tested against:
- galaxy morphology and stellar mass;
- surface brightness and gas fraction;
- distance and inclination;
- stellar mass-to-light ratios;
- external gravitational field and environment;
- acceleration-regime-dependent residual structure.

A fitted change in a0 can be an astrophysical signal, a model inadequacy, or a nuisance-parameter degeneracy. The analysis must distinguish these possibilities.

## 2. Relevant 2026 claims

A 2026 Frontiers paper titled “A regime-dependent constitutive exponent in SPARC rotation curves” reports evidence that a single universal exponent is insufficient and proposes regime-dependent effective coupling. The authors explicitly leave the physical mechanism unresolved and call for tests beyond SPARC, including clusters, weak lensing and ultra-diffuse galaxies. This is a published claim, not an independently replicated finding.

The 2026 Zhao–Famaey calibration reports that nuisance profiling moves the preferred shape exponent from about 0.74 to about 0.97 and changes the fitted acceleration scale. This is a warning that apparent non-universality can be entangled with baryonic systematics.

## 3. External-field effect

The external-field effect is formulation-dependent. In AQUAL/QUMOND-like MOND theories, a system's internal dynamics can depend on the external field even when the external field is nearly uniform across the system. It should be tested with a predeclared environmental estimator and a field solver or approximation appropriate to the formulation.

Do not simply add environment as a free covariate and call the result an EFE detection.

## 4. Proposed discriminating experiment

Fit a hierarchical model with:
- global \(a_0\);
- global transition-shape parameter(s);
- galaxy-level nuisance parameters;
- a predeclared environmental term derived from external mass distribution;
- random galaxy effects only where physically interpretable.

Compare:
A. universal transition, no EFE;
B. universal transition plus physically specified EFE;
C. varying transition shape by acceleration regime;
D. morphology/environment-dependent phenomenological alternative.

Use leave-one-galaxy-out predictive evaluation and preregistered residual diagnostics. A more flexible model must pay an explicit complexity penalty.

## Verdict

**PASS:** universality and environmental dependence are testable hypotheses.  
**UNRESOLVED:** whether reported regime dependence is physical or systematic.  
**FAIL:** asserting EFE from a generic correlation or declaring a0 non-universal from unprofiled fits alone.

## Sources

https://doi.org/10.3389/fspas.2026.1890948  
https://doi.org/10.1088/1402-4896/aed2ea  
https://astroweb.cwru.edu/SPARC/
