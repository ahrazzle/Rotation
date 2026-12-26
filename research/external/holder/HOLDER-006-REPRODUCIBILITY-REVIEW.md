# HOLDER-006 — Reproducibility and independent replication review

**Source revision:** `22ca6a1b8f97adf40b326c366404c118f7d6df00`  
**Disposition:** PASS — documented preregistration and traceability architecture; UNRESOLVED — independent clean-room reproduction.

## Repository-level evidence

The Holder study index reports:
- 155 test cards;
- 138 pre-registered and 17 exploratory;
- a registry and article packets mapping claims, methods and results;
- a preregistration archive, including a statement that 93/93 pre-registration documents preceded their corresponding results;
- code, result files, dataset source notes, report builders and a formal status report.

Its methods packet describes a common Phase 9 comparison using 153 SPARC galaxies and 3,168 points after the stated quality cuts, with galaxy-level five-fold cross-validation for universal parameters. Later nuisance-profiled fits explicitly model distance, inclination and stellar mass-to-light uncertainties.

The study also discloses methodological corrections, including a path-dependence fix to an earlier warm-start fitting procedure and a correction to the description of its acceptance scale. Such disclosures should be retained as part of the audit trail, not hidden by a polished summary.

## What is and is not established by these records

| Reproducibility element | Evidence found | Status |
|---|---|---|
| Source repository identity | Public GitHub repository and pinned revision | PASS |
| Pre-registration architecture | Registry, pre-registration documents and commit traceability described | PASS as documented |
| Model specification | Equations, parameters and code pointers in packet 02 | PASS as documented |
| Dataset provenance | Dataset inventory and source notes described in packet 03 | PASS as documented; licensing table has unresolved entries |
| Result-to-test traceability | Study index maps tests to result artifacts | PASS as documented |
| Clean-room environment rebuild by this auditor | Not executed | UNRESOLVED |
| Independent rerun of full test matrix | Not executed | UNRESOLVED |
| Reproduction from original upstream datasets | Not executed | UNRESOLVED |
| Independent transcription and data-pipeline validation | Not executed | UNRESOLVED |
| Independent external scientific replication | Not established by repository inspection | UNRESOLVED |

## Monolithic reproduction gate

Before treating Holder's numerical results as independently reproduced, a separate clean-room job should:

1. Clone the exact pinned source commit.
2. Capture submodules, LFS objects, gitignored input datasets and external data retrieval instructions.
3. Verify SHA-256 hashes of every input and generated artifact.
4. Build the documented Python environment from pinned dependency versions.
5. Run the repository's own test commands from a clean checkout.
6. Reconstruct at least one pre-registered primary result from raw/source data, not just cached result JSON.
7. Re-run all primary tests and compare outputs with committed results using declared numeric tolerances.
8. Independently check a sample of transcribed literature tables against original publications.
9. Archive command logs, environment manifest, data hashes, stdout/stderr, generated outputs and exact commit SHA.
10. Have an independent reviewer inspect the reproduction bundle.

## Important distinction

A committed result file, a checksum, a pre-registration and a passing internal test suite are valuable reproducibility controls. None alone demonstrates that an independent team can reconstruct the result from original sources. Similarly, internal blind splits are not the same as an independent laboratory replication.

## Decision

**PASS** — documented study traceability and pre-registration architecture.  
**UNRESOLVED** — independent full rerun, clean-room rebuild, source-data reconstruction, licensing audit and external replication.  
**NOT_APPLICABLE** — this repository-level review does not itself validate the physical correctness of the proposed HFT interpretation.

## Sources

- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/STUDY-INDEX.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/PREREGISTRATION.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/article/packets/03-data-and-methods.md
- https://github.com/RedWing-Duck/Galaxy-Rotation-Study/blob/main/WHERE-WE-ARE-NOW-FORMAL.md
