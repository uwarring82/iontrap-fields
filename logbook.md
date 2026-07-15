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

## 2026-07-15 — ownership-assignment gate resolved (Owner + Clean-room reviewer)
- **Owner (accountable signatory):** Ulrich Warring, University of Freiburg
  (Physikalisches Institut), ORCID 0000-0001-8081-9718 — scientific/legal ownership,
  release authorisation, tags, DOI minting. Metadata row filled.
- **Clean-room reviewer defined as LLM-performed** (task card metadata row + new
  § "Clean-room reviewer role (LLM-performed)"). The reviewer is an LLM, not a human:
  an advisory, reproducibility-instrumented auditor across three lenses — provenance/
  clean-room, derivation-correctness (independent of the *code*, not of the training
  corpus), and the 1.0 contract audit — emitting a dated, model-attributed,
  machine-readable **review record (a proposed sign-off)** per derivation path and per
  audit, bound to a git SHA and (for the audit) to the `manifest.json` checksums.
- **Honesty gate on the definition (why it is scoped advisory, not certifying).** The
  LLM reviewer **cannot** provide the legal clean-room ("Chinese wall") guarantee of
  demonstrable non-access to AGPL-3.0 `pytrans` — it was plausibly trained on that
  public source and cannot prove non-use — and shares **correlated blind spots** with
  any LLM implementer trained on the same corpus (weakest precisely on the
  copied-pattern case the role exists to catch). It is not legal counsel, is
  non-deterministic and sampled, and makes algebra/citation errors. Its records are
  decision-support only; a green review is not evidence of non-copying.
- **Owner remains accountable; counter-sign requires diligence.** Every record ships
  `PENDING_OWNER_COUNTERSIGN` and reaches `IN_FORCE` only after the Owner independently
  verifies the legally load-bearing findings (each citation against the actual paper;
  the AGPL-proximity determination directly, treating a non-flag as not a clearance)
  and appends a counter-sign line (date + name + ORCID + accept/reject/conditions). No
  Spike A or release gate passes without a counter-signed record; amendments mark
  affected records `STALE`.
- **Mechanical guards baked into the reviewer definition:** the AGPL-proximity scan is
  a deterministic token/AST tool (not an LLM judgement); the LLM instance that inspects
  `pytrans` for a formula may not re-derive that formula; the reviewing instance/model
  must differ from any LLM implementer; verbatim prompt + output retained.
- **Risk register:** RF phase convention, arbitrary-polygon provenance, polygon-edge
  singularities, AGPL proximity, cross-repo version skew, and cross-platform numerical
  tolerance now name Owner (accountable) + LLM reviewer (advisory).
- Provenance of this entry: definition drafted via a 4-lens + synthesis + adversarial-
  critique LLM workflow; the critic rejected the first synthesis (overclaim: conflating
  a counter-signed review with clean-room/non-access evidence) and the corrected
  version was adopted.
- Refs: D6 (contract versioning), D7 (clean-room MIT), D12 (oracles/audit); risks —
  AGPL proximity, arbitrary-polygon provenance, RF factor-of-2, polygon-edge
  singularities, cross-repo version skew. Cross-ref: task card § Clean-room reviewer
  role (LLM-performed).

## 2026-07-15 — clean-room reframed as best-effort discipline (no non-access guarantee)
- Softened the clean-room framing per Owner decision: the project claims a **documented
  best-effort clean-room discipline** (citation-traced independent implementation from
  published sources; AGPL-3.0 `pytrans` numerical-validation-only) and **does not claim
  a legal non-access ("Chinese wall") guarantee**.
- Rationale: the specifications are public (published papers) and physical laws /
  equations are not copyrightable — only `pytrans`'s specific code expression is — so a
  *guaranteed* clean-room was the wrong, unprovable frame. The genuine, retained
  obligation is simply **not to copy `pytrans` code** (kept: validation-only + neutral
  numerical file interchange). Reframing lowers, not raises, legal exposure.
- Scope: task card § "Clean-room reviewer role (LLM-performed)" — Mandate + LIMITATIONS
  wording + the metadata reviewer row. The LLM reviewer role and its LIMITATIONS are
  retained in substance (smallest-diff option chosen). Not legal advice; AGPL point to
  be confirmed with counsel if the Owner wishes.
- Refs: D7 (clean-room MIT — reinterpreted as best-effort discipline); risk "AGPL
  proximity (pytrans)".

## 2026-07-15 — external critical review verified + M0 remediation (card bumped to v1.2)
- Two LLM critical reviews were run against the M0 repo. Findings independently
  **verified** (not taken on trust, per the reviewer-role stance): the bootstrap push
  **failed CI on all six matrix legs** at `mypy --strict src` (run 29411230631) — the
  `FieldModel` methods had no return annotations (3 `no-untyped-def`). `ruff` passed;
  `pytest` never ran. So the "M0 green" claim was false.
- Reviews were **partly overstated**: `manifest.json`, MkDocs/`docs`, and the
  contract-compatibility matrix are Spike-A / process-level items, not M0 defects; the
  "Python 3.9.7 too old" note was a reviewer-environment artifact (repo requires >=3.11).
- Owner decisions (this session): (1) **green now, design in Spike A** — honest
  provisional return types + docs corrected, full return-shape design deferred to A.1-A.4;
  (2) `Regime` / `RFAmplitudeConvention` become real **`str, Enum`** types (satisfies
  "enums not prose"); (3) apply fixes, **bump the card to v1.2**, commit, push.
- Changes: `contracts.py` (enums + provisional return types + fixed the `b_field`
  present-vs-absent contradiction: always present, returns `None` for ordinary Paul);
  `__init__.py` (`__version__`); `test_contracts.py` (enum members + structural
  `FieldModel` conformance smoke tests); new `CITATION.cff`; `pyproject.toml` (dropped
  unused `scipy`, added classifiers, de-ambiguated the dependency-direction comment);
  `README.md` (softened clean-room claim; fixed the dead deliberation-log reference);
  CI (`permissions: contents: read`, pip cache); `CHANGELOG.md`.
- **Deferred (honestly, not silently):** `uv.lock` (no `uv` in this environment) →
  Spike A; the full contract-compliance harness + `FieldModel` return-shape design →
  Spike A (A.1-A.4); extending `mypy --strict` to `tests` and `ruff format --check` →
  CI hardening later (kept out now to guarantee a green matrix).
- Amendment procedure honoured: this entry + minor-version bump (v1.1 → v1.2; file
  renamed `iontrap-fields-taskcard-v1_1.md` → `...-v1_2.md`).
- Refs: D6 (contract versioning), D9 (RF phasor / derivative orders), D12 (audit);
  risks — RF factor-of-2 (convention enum), cross-platform tolerance. Cross-ref: task
  card § M0 post-review correction.
