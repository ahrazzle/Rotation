# A0-002 — Interpolation-function crosswalk

**Disposition:** PASS for model-family comparison; UNRESOLVED for a uniquely preferred law.

## 1. Conventions

Use \(x=g_N/a_0\) and define \(g=g_N/\mu(x)\). Equivalently, a boost function \(\nu(y)\) may be used with \(y=g_N/a_0\) in an algebraic approximation. Do not mix the two conventions without converting them.

## 2. Standard comparison family

### Simple μ function

\[
\mu(x)=\frac{x}{1+x}.
\]

### Standard μ function

\[
\mu(x)=\frac{x}{\sqrt{1+x^2}}.
\]

### Zhao–Famaey generalized family

\[
\mu_n(x)=\frac{x}{(1+x^n)^{1/n}}.
\]

The generalized family reduces to the standard form at n=2. The transition sharpness changes with n; asymptotic limits must be checked explicitly.

### Empirical RAR family

The RAR can be represented by a smooth acceleration-dependent boost function. It is an empirical relation, not automatically a derivation of a relativistic theory.

## 3. 2026 literature result

Caillahua Mendoza's accepted manuscript, online 23 December 2026, reports a joint fit of the Zhao–Famaey family and a0 to the full public SPARC sample (175 galaxies, 3,391 points). It reports n=0.736 and a0=7.568×10⁻¹¹ m s⁻² for its baseline fit, with galaxy-bootstrap uncertainty n≈0.73 and a0≈7.5×10⁻¹¹ m s⁻². When disc/bulge mass-to-light ratios, distance and inclination nuisance parameters are profiled, it reports n=0.97 and a0=1.09×10⁻¹⁰ m s⁻².

The same manuscript reports a reduced chi-square around 12, Solar-System conflicts for its n<1 best fit, and a factor-of-about-two mass shortfall at Abell 133 r500. These are the paper's reported results, not results reproduced by Monolithic.

Interpretation: the apparent preferred boundary shape is sensitive to the baryonic nuisance treatment, and a galaxy-scale improvement does not establish a globally viable force law.

## 4. Required comparison

Freeze a single likelihood and compare:
- Newtonian baryons-only baseline;
- simple μ;
- standard μ;
- Zhao–Famaey n-family;
- empirical RAR interpolation;
- a flexible spline or monotone transition only as a clearly penalized exploratory model.

Report galaxy-blocked predictive score, residual scatter, parameter uncertainty, posterior predictive checks, and out-of-domain constraints separately. Do not choose the best law using in-sample chi-square alone.

## Verdict

**PASS:** multiple interpolation families have distinct transition shapes and can be compared.  
**UNRESOLVED:** which family generalizes across galaxies and independent regimes.  
**FAIL:** treating one SPARC best fit as proof of a complete viable theory.

## Sources

https://doi.org/10.1088/1402-4896/aed2ea  
https://astroweb.cwru.edu/SPARC/
