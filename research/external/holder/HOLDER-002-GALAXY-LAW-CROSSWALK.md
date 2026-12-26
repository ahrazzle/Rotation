# HOLDER-002 — Galaxy rotation laws and model crosswalk

**Source revision:** `22ca6a1b8f97adf40b326c366404c118f7d6df00`  
**Disposition:** PASS — model definitions and distinctions crosswalked; UNRESOLVED — independent numerical reproduction.

## Question

Which parts of the Holder galaxy-dynamics programme can inform Monolithic Rotation, and which are physically distinct from cosmological vorticity?

## Holder's model hierarchy

The study's Phase 9 pre-registration specifies a common visible-matter model and compares:

| ID | Model | Role |
|---|---|---|
| M0 | Baryons only | Newtonian visible-matter baseline |
| M1 | H-01 constant pitch | Operationalized HFT proposal |
| M2 | H-01W universal worldline parameter | Operationalized HFT proposal |
| M3 | H-01W with baryonic Tully–Fisher scaling | Operationalized HFT proposal |
| M4 | NFW halo | Dark-matter halo benchmark |
| M5 | MOND/RAR | Modified-dynamics benchmark |

The study then examines further variants, including an empirical switched law, MOND relatives, MOG, AQUAL/f(T)-type constructions and exploratory field-coupling forms. These must retain their separate proposer/status labels.

### Key equations

The constant-pitch operationalization is:
[
E(r)=v^2-v_b^2=rac{Gamma a r}{r^2+a^2}.
]
Its distinctive shape predicts a single peak at (r=a), with reciprocal threshold radii satisfying (r_-r_+=a^2).

The H-01W worldline model is operationalized as:
[
v^2=v_b^2+h v_0v,
qquad
v=rac{h v_0}{2}+sqrt{rac{v_0^2}{4}+v_b^2}.
]
The study's distinctive local handedness signature is an opposite-disk speed gap equal to (v_0).

The later switched phenomenological law is:
[
g=g_N+Wsqrt{g_Na_0},
qquad
W=rac{1}{1+(g_N/g_c)^2}.
]
This is described by the study as a MOND-like working law, not as a distinctive HFT confirmation.

## Direct comparison with Monolithic Rotation

| Concept | Holder meaning | Monolithic meaning | Crosswalk result |
|---|---|---|---|
| Circular speed (v(r)) | Orbital speed in a galaxy potential | Local astronomical rotation, not cosmic vorticity | Related observable; not equivalent |
| Angular momentum / handedness | Direction of disk rotation relative to proposed field | Orientation-dependent physical observables | Potential test-design bridge; field direction must be independently defined |
| Torsion (	au) | Frenet torsion of a helix in the operationalized HFT geometry | Spacetime torsion or other connection/geometric quantities, depending on formal definition | **Not interchangeable** |
| Vorticity (omega_{ab}) | Not automatically measured by a fitted galaxy rotation law | Antisymmetric projected derivative of a specified timelike congruence | Requires an observer field and covariant construction |
| Extra radial acceleration | Modified galaxy dynamics | Not itself a measurement of cosmic rotation | Different physical claim |
| Rotating spacetime | Not established by a galaxy rotation-curve fit | Requires metric, congruence, field equations and source | Separate research obligation |

## Reported outcomes — attributed, not independently reproduced here

The Holder formal status report states:
- the original constant-pitch peak signature was not supported;
- the H-01W always-on inner boost was absent at a reported 14-sigma level;
- the original HFT-specific handedness and related signatures were not established;
- a MOND-like switched phenomenological law survived portions of the galaxy-scale programme;
- the surviving law then encountered serious failures at other scales and in some field-equation realizations.

These are **Holder-reported conclusions**. This crosswalk does not independently recompute their significances or fit statistics.

## Interpretation

A galaxy rotation curve constrains the relation between luminous matter and orbital motion. It does not, by itself, establish a nonzero cosmological matter-congruence vorticity. Likewise, a Frenet torsion of a curve is a property of that curve, not automatically Cartan spacetime torsion.

## Decision

**PASS** — the model families and semantic distinctions are explicitly mapped.  
**UNRESOLVED** — full numerical replication and a common-data re-fit have not been performed.  
**NOT_APPLICABLE** — no Holder galaxy model is, by itself, a direct test of the Monolithic ME-056 cosmological scalar equation.

## Sources

- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/PREREGISTRATION.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/article/packets/01-hft-statement.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/article/packets/02-models.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/WHERE-WE-ARE-NOW-FORMAL.md
- Monolithic: https://github.com/enuminous/Rotation/blob/main/docs/WHAT_ROTATION_MEANS.md
- Monolithic: https://github.com/enuminous/Rotation/blob/main/docs/COSMOLOGY.md
