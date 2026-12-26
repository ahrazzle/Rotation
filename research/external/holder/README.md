# Holder Galaxy Rotation Study — Monolithic Rotation integration

**Review date:** 2026-12-26  
**External source revision:** `22ca6a1b8f97adf40b326c366404c118f7d6df00`  
**Status:** EXTERNAL EVIDENCE CROSSWALK — not a reproduction or confirmation of cosmic rotation.

This six-part series records how the public [RedWing-Duck/Galaxy-Rotation-Study](https://github.com/RedWing-Duck/Galaxy-Rotation-Study) informs the Monolithic Rotation research programme.

| Entry | Scope | Current disposition |
|---|---|---|
| [HOLDER-001](HOLDER-001-PROVENANCE.md) | Provenance, source pin, access and attribution | PASS for provenance; UNRESOLVED replication |
| [HOLDER-002](HOLDER-002-GALAXY-LAW-CROSSWALK.md) | Galaxy laws and model comparison | PASS for crosswalk; UNRESOLVED re-fit |
| [HOLDER-003](HOLDER-003-HANDEDNESS-COUNTERROTATION.md) | Counter-rotation and handedness | PASS for test architecture; UNRESOLVED reanalysis |
| [HOLDER-004](HOLDER-004-TORSION-VORTICITY-BRIDGE.md) | Frenet torsion, fluid vorticity, congruence vorticity, Cartan torsion | PASS distinctions; FAIL direct equivalence |
| [HOLDER-005](HOLDER-005-LENSING-MULTISCALE-CONSTRAINTS.md) | Lensing and multi-scale constraints | PASS relevance; UNRESOLVED common-data analysis |
| [HOLDER-006](HOLDER-006-REPRODUCIBILITY-REVIEW.md) | Reproducibility and independent replication | PASS documented traceability; UNRESOLVED clean-room rerun |

## Overall conclusion

Holder's project is a valuable external galaxy-dynamics benchmark. It tests orbital rotation, proposed handedness effects and gravity models against a wide range of astrophysical observations. It does **not** directly measure the invariant vorticity of a cosmological matter congruence.

The most important mathematical safeguard is to keep the following distinct:
- Euclidean Frenet torsion of a helix;
- curl/vorticity of a fluid velocity field;
- relativistic vorticity of a specified timelike congruence;
- Cartan torsion of an affine connection.

No substitution among these is justified without an explicit derivation.

## Audit boundary

This was a source-pinned repository inspection and conceptual crosswalk. No full Holder checkout, complete data reconstruction, clean-room environment build, full numerical rerun or independent observational analysis was executed. All Holder numerical outcomes are attributed to Holder's own formal status report. The Monolithic cosmic-rotation hypothesis remains observationally unestablished.

## Pinned source

https://github.com/RedWing-Duck/Galaxy-Rotation-Study/commit/22ca6a1b8f97adf40b326c366404c118f7d6df00
