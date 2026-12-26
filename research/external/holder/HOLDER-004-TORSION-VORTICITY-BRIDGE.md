# HOLDER-004 — Torsion, vorticity and geometric bridge audit

**Source revision:** `22ca6a1b8f97adf40b326c366404c118f7d6df00`  
**Disposition:** PASS — inequivalent mathematical objects distinguished; FAIL — no direct equivalence established; UNRESOLVED — any deeper covariant bridge.

## Core issue

The word *torsion* appears in multiple mathematical settings. A correct crosswalk must identify the object, its defining space, indices, connection and units before comparing it with vorticity.

### 1. Holder's helix torsion

The Holder HFT operationalization defines the Euclidean Frenet curvature and torsion of a helix:
[
kappa=rac{r}{r^2+a^2},qquad
	au=rac{a}{r^2+a^2}.
]
Here (r) and (a) are lengths and (	au) has units of inverse length. This is the torsion of a space curve in Euclidean three-space. It changes sign with helix handedness under the stated convention.

### 2. Monolithic fluid vorticity

Our ME-055 crosswalk uses:
[
oldsymbol{Omega}_U=
abla	imesmathbf v_U
]
for a specified velocity field in the relevant three-dimensional setting. For rigid rotation (mathbf v=(-omega y,omega x,0)),
[

abla	imesmathbf v=(0,0,2omega).
]
Thus vorticity magnitude is twice angular speed for this rigid-rotation convention.

### 3. Relativistic congruence vorticity

For a unit timelike congruence (u^a), define the spatial projector
[
h_{ab}=g_{ab}+u_a u_b
]
under the ((-+++)) convention, and the projected antisymmetric derivative
[
omega_{ab}=h_a{}^c h_b{}^d
abla_{[c}u_{d]}.
]
This is a property of a specified observer/matter congruence in spacetime. It is not the Frenet torsion of a selected spatial orbit.

### 4. Cartan torsion

For an affine connection (Gamma^a{}_{bc}), Cartan torsion is
[
T^a{}_{bc}=2Gamma^a{}_{[bc]}.
]
It is a tensor associated with the antisymmetric part of the connection. It is not automatically equal to either Frenet torsion or congruence vorticity.

## Result

| Comparison | Result |
|---|---|
| Frenet torsion ↔ fluid vorticity | Both can encode orientation/handedness, but are different objects with different definitions and units |
| Fluid curl ↔ relativistic congruence vorticity | A nonrelativistic/rigid-flow limit can relate them after conventions and observer field are specified |
| Congruence vorticity ↔ Cartan torsion | Distinct geometric objects; no identity without a specified theory and connection |
| Holder (	au) ↔ ME-055 (Omega_U) | No direct equality; dimensional and definitional mismatch |
| Holder torsion ↔ ME-056 (Omega^2/a^2) | No derivation or justified substitution found in inspected sources |

## Consequence for Monolithic

Do not substitute Holder's (	au) into ME-055/056. A legitimate bridge would require:
1. a specified spacetime metric and connection;
2. a timelike physical congruence (u^a);
3. a declared map from the helix parameterization to physical worldlines;
4. a derivation of the congruence's projected vorticity;
5. consistent dimensions and normalization;
6. an observable that distinguishes vorticity from shear, curvature and local orbital angular momentum.

The Monolithic repository already records the rigid-flow factor-of-two normalization and the ME-056 curvature/rotation degeneracy. This Holder comparison reinforces those obligations; it does not discharge them.

## Decision

**PASS** — definitions, dimensions and mathematical domains distinguished.  
**FAIL** — no direct identification of Holder's Frenet torsion with ME-055/056 vorticity is justified.  
**UNRESOLVED** — a model-specific covariant bridge could be proposed and independently derived, but none is established here.

## Sources

- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/article/packets/01-hft-statement.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/article/packets/02-models.md
- https://github.com/enuminous/Rotation/blob/main/docs/EFMW_CROSSWALK.md
- https://github.com/enuminous/Monolithic-102-Zoo-Lean4/blob/main/analysis/Vorticity.lean
- https://github.com/enuminous/Monolithic-102-Zoo-Lean4/blob/main/analysis/RotatingCosmology.lean
