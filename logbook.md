# iontrap-fields — development logbook

Append-only development narrative and provenance trail (task card 1.A; mirrors
`iontrap-dynamics/WP/LOGBOOK.md`). Distinct from `CHANGELOG.md` (user-facing
releases). Each entry: what changed, why (decision ID), risks touched, cross-refs.

## 2026-07-15 — M0 repository bootstrap
- Created the minimal repository at `0.0.0.dev0`: `pyproject.toml` (hatchling,
  MIT, requires-python >=3.11), `LICENCE`, `README`, `contracts.py`, CI matrix
  (3.11/3.12 x Linux/macOS/Windows; ruff + `mypy --strict` + pytest), this logbook.
- `contracts.py` seeds the interoperability core: `FieldModel` protocol,
  `Regime` / `RFAmplitudeConvention` enums, `CONTRACT_VERSION = "1.0.0"`.
- Refs: D1 (build the layer), D2/D9 (regimes, canonical RF phasor), D3 (species-
  agnostic), D6 (contract versioning), D7 (clean-room MIT), D8 (contract).

## 2026-07-15 — Plan amendments folded from review passes 7-8
Recorded here rather than in further doc-only revision rounds.
- **Gate restructure (resolves a circular gate).** M0 (repo now) -> Spike A
  (validate architecture) -> **release gate** (authorise `v0.1.0` tag, PyPI,
  Zenodo DOI). The former "scaffold gate" was circular: the logbook is mandatory
  from commit 1, yet the gate purported to authorise creating the repo the commits
  live in. Renamed accordingly.
- **Spike A scope narrowed to match the frozen deliberation.** Spike A gate = ONE
  analytic Paul model (infinite linear Paul) + Mg/Ba/mixed + the complete
  round-trip. Hyperbolic Paul, surface-electrode and Penning are post-gate v0.1.0
  work; the **release gate** requires the full declared model set. Prevents a hard
  arbitrary-polygon implementation from blocking architecture validation.
- **Contract declared stable:** `CONTRACT_VERSION = "1.0.0"` (D6).
- **Seam ownership + dependency direction.** `FieldModel` / `ConfiguredFieldModel`
  owned here; `PotentialEnergyModel` + the field-to-energy adapter owned by
  iontrap-structure; fields carries no runtime dep on structure.
- **Structure refactor corrections.** `HarmonicTrap.energy()` must ALSO gain the
  `charges` argument (not only gradient/hessian); it documents the degeneracy
  ("`charges` accepted for protocol compliance, unused"). Scaling policy: generic
  models take an explicit `SolverScale`; automatic inference is permitted only when
  a positive local stiffness can be certified; `HarmonicTrap` retains its present
  automatic scaling. Avoids undefined behaviour at saddles / displaced minima /
  soft modes.
- **Penning gets its own milestone** as a separate `ConfiguredFieldModel`
  implementation (outside the electrode-basis construction): static quadrupole +
  configurable uniform `B0`; `penning_field_only`; analytic omega_z / omega_pm
  convenience oracle; enforced rejection by the scalar structure adapter.
  `b_field` is order-0-only in v0.1.0.
- **Acceptance criteria sharpened.** Scale-aware thresholds fixed before
  implementation (no bare "within tolerance"); electrode edges / singular
  boundaries excluded from surface-model validity domains; third derivatives
  checked via analytic-coefficient or complex-step/polynomial oracles (not naive
  finite differences); mixed-species primary oracle = generalized-eigenproblem
  residual unless a closed form exists; "dynamics consumes ModeConfig" := builds a
  Lamb-Dicke parameter and one sideband Hamiltonian, not mere instantiation;
  contract stamp target = a checksummed `manifest.json` + numerical arrays.
- **Hardening.** `mypy --strict`; lock via `uv.lock`; MkDocs (siblings confirmed);
  Python >=3.11 (CI 3.11/3.12). Task card metadata (ID/owner/reviewer/deps/amendment
  procedure) added. Cross-repo fixes (dynamics README v0.6.0->0.7.0 drift; structure
  Pages PR) handed off to their own repos, not owned by this card.
- **Scope wording (task card §6):** finite planar *gaps* (analytic, Schmied-based,
  deferred) separated from genuinely BEM-dependent cases (thickness, dielectric,
  multilayer, non-planar).
- **Added risks:** polygon-edge singularities; cross-repo version skew;
  cross-platform numerical tolerance.
