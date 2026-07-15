# Task Card v1.2 — `iontrap-fields`

| | |
|---|---|
| **Card ID** | ITF-TC-001 |
| **Target repo** | `github.com/uwarring82/iontrap-fields` |
| **Depends on** | `iontrap-structure` (consumer of the fields seam), `iontrap-dynamics` (end of chain) |
| **Owner** | Ulrich Warring — University of Freiburg, Physikalisches Institut, Freiburg, DE ([ORCID 0000-0001-8081-9718](https://orcid.org/0000-0001-8081-9718)). Accountable signatory: scientific/legal ownership, release authorisation, tags, DOI minting. |
| **Clean-room reviewer** | **LLM-performed** — advisory, non-accountable. Automated provenance + correctness + contract auditor; produces a *proposed* sign-off record per derivation path and for the 1.0 audit, which the **Owner independently verifies and counter-signs** (full mandate: [§ Clean-room reviewer role](#clean-room-reviewer-role-llm-performed)). Supports a **documented best-effort** clean-room *discipline* — **no legal ("Chinese wall") non-access guarantee is claimed**; Ulrich Warring remains the accountable signatory. |
| **Amendment procedure** | append to `logbook.md` with a dated entry + decision ref; bump this card's minor version |
| **Source of truth** | frozen deliberation log v1.0 (decisions D1-D12, OQ1-OQ5) |

> **Status:** **M0 bootstrapped** (repo now exists at `0.0.0.dev0`). Authorised for
> **Spike A** implementation. **`v0.1.0` is release-gated** on the analytic
> round-trip and the declared model set. This card describes sequencing, not a
> schedule (no dates).

**Sequence (resolves the earlier circular gate):**

    M0  ──►  Spike A  ──►  RELEASE GATE
    (repo,   (validate      (authorise v0.1.0 tag,
     done)    architecture)  PyPI publish, Zenodo DOI)

*The former "scaffold gate" was circular — the logbook is mandatory from commit 1,
yet the gate purported to authorise creating the repo those commits live in. M0
now creates the minimal repo first; the gate is a **release** gate.*

**First gate before any milestone:** the **ownership-assignment gate** — fill the
Owner and Clean-room reviewer rows above before Spike A starts.

---

## M0 — repository bootstrap  ✅ (done this session)
Minimal repo at `0.0.0.dev0`: packaging (hatchling, `requires-python >=3.11`),
MIT licence, `contracts.py` (the `FieldModel` protocol + `Regime` /
`RFAmplitudeConvention` as real `str, Enum` types + `CONTRACT_VERSION = "1.0.0"`),
CI matrix (3.11/3.12 × Linux/macOS/Windows; ruff + `mypy --strict src` + pytest),
`logbook.md`, `CHANGELOG.md`, `CITATION.cff`. Package imports; `ruff` +
`mypy --strict src` + contract smoke tests green in CI.

> **Post-review correction (2026-07-15).** The first bootstrap push failed CI on all
> six legs (`mypy --strict` — the `FieldModel` methods lacked return annotations);
> fixed. `CONTRACT_VERSION = "1.0.0"` pins the **enum / regime / metadata** surface;
> the `FieldModel` return-array **layout is provisional at M0** (honestly typed;
> shape TBD) and is finalized in Spike A (A.1-A.4), which may warrant a version bump.
> `uv.lock` is deferred (no `uv` in the bootstrap environment) — tracked for Spike A.

---

## Cross-cutting requirements
- **`logbook.md`** (mandatory, append-only) — development narrative + provenance +
  clean-room derivation notes. Distinct from CHANGELOG. (Mirrors `iontrap-dynamics/WP/LOGBOOK.md`.)
- **Conventions** — SI; rad·s⁻¹; explicit frames; enums not prose
  (`rf_amplitude_convention`, `regime`); `ModeConfig` eigenvector normalisation.
- **Contract** — `CONTRACT_VERSION = "1.0.0"` (declared stable, D6); stamped into
  the **artifact family** = a checksummed `manifest.json` + the numerical arrays.
- **Seam ownership / dependency direction** —
  `FieldModel` / `ConfiguredFieldModel` owned by **fields**;
  `PotentialEnergyModel` + the field→energy adapter owned by **structure**
  (structural typing, or an optional `fields` extra). **`iontrap-fields` must not
  acquire a runtime dependency on `iontrap-structure`.**
- **Toolchain (choices closed)** — `mypy --strict`; lockfile `uv.lock`; MkDocs
  (siblings confirmed); SPDX headers.

### FAIR — code-level (repo-enforced) vs process-level (governance)
| Facet | **Code-level (enforced in this repo)** | **Process-level (governance)** |
|-------|----------------------------------------|--------------------------------|
| Findable | `pyproject` metadata, keywords, `CITATION.cff`, logbook/CHANGELOG history | Zenodo DOI **minted by the owner at the `v0.1.0` tag** |
| Accessible | public repo, `pip install -e`, machine-readable metadata | data-access policy → **Task Card v1.1-data (OQ3)** |
| Interoperable | versioned `FieldModel`/`PotentialEnergyModel`; `regime`/convention enums; SI + frames | contract-compatibility matrix maintained across the family |
| Reusable | MIT licence, typed/tested API | documented clean-room derivation paths (Milestone A.1 + release set) |

---

## Clean-room reviewer role (LLM-performed)

**Mandate.** The clean-room reviewer is an LLM, not a human. **The project claims a
*documented best-effort* clean-room discipline — citation-traced independent
implementation from published sources, with AGPL-3.0 `pytrans` used for numerical
validation only — and does *not* claim, or require anyone to certify, a legal
non-access ("Chinese wall") guarantee** (see LIMITATIONS). Within that discipline the
reviewer is an **advisory, reproducibility-instrumented auditor** that, for each
declared derivation path and for the 1.0 contract audit, traces provenance, re-derives
the physics *against the cited published source*, mechanically checks contract
conformance, and emits a dated, machine-readable **review record (a *proposed*
sign-off)** bound to a git SHA. Every record is `PENDING_OWNER_COUNTERSIGN` until the
Owner (Warring, ORCID 0000-0001-8081-9718) counter-signs it; the reviewer holds **no**
accountability, release authority, or power to certify the discipline was met, and
**does not itself sign off**. Its output is decision-support input to the Owner's
sign-off, never the sign-off. The re-derivation is independent of the *implementation
code*, but **not** independent of the reviewer's training corpus (see LIMITATIONS).

### Duties

**A. Provenance & clean-room (advisory, legal-adjacent).**
- Maintain a per-formula provenance map: `src/` location → cited **published,
  non-pytrans** equation (author, year, journal, eq. no.) → logbook derivation note.
  **FAIL** any implemented formula lacking a published citation. Every citation is a
  *proposed* attribution the Owner must verify against the paper (see § Owner
  counter-sign diligence).
- AGPL-proximity scan of `src/` against a local `pytrans` checkout at pre-declared
  thresholds. The scan **must be a deterministic/mechanical tool** (token / AST /
  identifier / structure similarity), not an LLM judgement, so that its results are
  reproducible and so the reviewer is not seeded by reading `pytrans`. Thresholds are
  set or approved by the Owner (with counsel if needed); a **non-flag is not a
  clearance** (false negatives are expected — see LIMITATIONS). Each flag is resolved
  by re-derivation from the published source or by removal **before the gate**; the
  LLM instance that inspected `pytrans` for a given formula **must not** be the
  instance that produces that formula's re-derivation.
- `pytrans` containment: imported only under `tests/` or a wheel-excluded validation
  module; optional dev extra, **never** a runtime dep; built sdist/wheel free of
  `pytrans` code and AGPL text; cross-checks via **neutral numerical file interchange
  only** (arrays + checksums, never lifted symbolic/structure).
- Licence hygiene: MIT `SPDX-License-Identifier` on every source file; MIT consistent
  across `LICENCE` / `CITATION.cff` / `pyproject`; no stray AGPL text.
- Flag provenance-risk formulas: arbitrary-polygon → House 2008 / Wesenberg 2008;
  planar gaps → Schmied 2010. An untraceable formula is an unresolved provenance risk
  that **blocks the affected model**.

**B. Scientific correctness (derivation-checker, code-independent not
source-independent).**
- Per path: an equation ↔ implementation ↔ **re-derivation** table with an SI /
  rad·s⁻¹ dimensional check on each term. The re-derivation is independent of the
  implementation code; it is **not** proof, because it may reproduce the reviewer's
  memorised derivation of the same published result.
- Closed-form-limit recovery to a **scale-aware threshold fixed before
  implementation**: infinite linear Paul → Mathieu secular limit; hyperbolic Paul →
  analytic ω_z/ω_r; Penning → ω_z, ω_± = (ω_c/2) ± √((ω_c/2)² − ω_z²/2).
- Harmonicity: ∇²φ = 0 in the source-free region; curl-by-construction (**E = −∇φ**
  from the single complex phasor, not a separately coded E); `b_field` order-0
  trivially div/curl-free and no order>0 path reachable in v0.1.0.
- Oracle soundness & **non-circularity**: analytic-coefficient / complex-step
  (holomorphic expressions only) / polynomial oracles, **not** naive finite
  differences; oracle degree > derivative order; the oracle must not reuse the
  implementation's own derivative code.
- RF factor-of-2: pseudopotential map U = q²|∇φ_rf|²/(4mΩ²) consistent under **both**
  `peak` and `rms`; the √2 applied exactly once (not double-counted against Mathieu
  q); tests present at both convention settings. RF exercised through order 3, DC
  through order 2.
- Mixed species: primary oracle = generalized-eigenproblem residual; q²/(4mΩ²)
  weighting yields distinct ²⁵Mg⁺ vs ¹³⁸Ba⁺ wells.
- Every asserted re-derivation ships as a **runnable** symbolic/numeric check, not
  prose. Where feasible, verdict stability is probed by re-running the check; a
  verdict that changes on re-run is reported, not hidden.

**C. Contract 1.0 audit (mechanical, at a named SHA).**
- `CONTRACT_VERSION == "1.0.0"`; `FieldModel` protocol shape and default derivative
  orders (DC→2, RF→3, B→0); `Regime` / `RFAmplitudeConvention` enum membership;
  regime + metadata invariants **machine-enforced/tested** (`penning_field_only` ⇒
  `phi_rf` raises and φ_rf/Ω_rf absent; ordinary Paul ⇒ `b_field` absent; `b_field`
  order-0 only) — flag any that live only in the docstring.
- Harness has teeth: a deliberately-broken stub **fails** — re-run pytest to observe
  red, don't trust a description.
- `manifest.json` stamp: carries `CONTRACT_VERSION` + package version + per-array
  checksum; **recompute** every checksum against the shipped arrays.
- SemVer separation (package version vs contract version; at a release tag
  version==tag==CHANGELOG heading); CI matrix (3.11/3.12 × Linux/macOS/Windows,
  `fail-fast:false`, ruff + `mypy --strict` + pytest); `uv.lock` present and
  installed; `CITATION.cff` present; no `src/` import of `iontrap_structure`;
  contract-compatibility matrix consistent with consumers.
- **Reproduce before certifying**: re-run ruff/mypy/pytest on the interpreters
  actually available and record the observed result + audited SHA + tool versions.
  The Windows/macOS CI legs the reviewer cannot execute are reported as **unverified**,
  not as passed.

**D. Recording & process.**
- One structured review record per target with a stable `review_id` (`ITF-REV-<n>`):
  `date`, `target`, `scope_commit` (full SHA), `artifact_checksums`, `decision_refs`
  (D1–D12/OQ), `risk_rows_discharged`, `residual_risk`, `clean_room_citations`
  (marked *proposed, pending Owner verification*), `no_pytrans_attestation`, `verdict`
  (`pass` | `pass_with_conditions` | `fail`), `verdict_stability` (stable / varied on
  re-run), `conditions`, `review_provenance` (model id+version; **verbatim** prompt
  and **verbatim** model output retained, with a hash for integrity — a hash alone is
  not sufficient; tool access; the distinct implementer-vs-reviewer instance/model
  identities per § Separation of instances; input set = card minor version +
  deliberation log v1.0 + cited papers), `status`, `supersedes`, and an empty
  `owner_countersign` block.
- Append every record to `logbook.md` in the house convention (what / why (decision
  ID) / risks touched / cross-refs); **append-only** — a correction is a **new**
  superseding entry naming the superseded `review_id`, never an in-place edit.

### Separation of instances (partial, non-legal mitigation)
The reviewing LLM instance/session **must be distinct** from any LLM used to implement
the covered formulas, and both identities are recorded in `review_provenance`. This
reduces — but does **not** eliminate — shared-error and shared-copying risk, because
distinct instances of models trained on overlapping corpora have **correlated blind
spots**. It is not a personnel separation and confers no legal clean-room status.

### Owner counter-sign diligence
Before counter-signing, the Owner (or delegated counsel for legal items) must
**independently verify the legally load-bearing findings**, not merely accept the
record:
- every `clean_room_citation` checked against the actual published paper (author,
  year, journal, equation number, and that the equation says what is claimed);
- the AGPL-proximity determination and containment claims reviewed directly, treating
  the LLM's non-flag as *not* a clearance;
- any residual risk and condition read and resolved.
Counter-signing without this diligence is a rubber stamp and defeats the design. The
Owner may accept, reject, or accept-with-conditions.

### Sign-off / deliverable format
Per target the reviewer delivers: (i) the provenance table + mechanical
AGPL-proximity report + containment/licence checklist (lens A); (ii) the re-derivation
table + limit residuals + oracle-independence assessment + runnable checkset (lens B);
(iii) the line-by-line contract-conformance checklist + recomputed-checksum report
(lens C); (iv) the structured review record embedded in a dated `logbook.md` entry,
stamped with the reviewing model id/version and prompt (retained verbatim) and
carrying an explicit "advisory, not a legal certification" disclaimer. Each record is
held at `PENDING_OWNER_COUNTERSIGN`; it becomes `IN_FORCE` only when the Owner appends
a counter-sign line (date + name + ORCID + accept/reject/conditions) **after
performing the § Owner counter-sign diligence**. **The reviewer never sets `IN_FORCE`
itself.**

### LIMITATIONS (what an LLM reviewer CANNOT certify)
- **Best-effort discipline, not a legal ("Chinese wall") guarantee.** No non-access
  guarantee is claimed — and none could be given here. The reviewer cannot demonstrate
  that whoever/whatever saw AGPL-3.0 `pytrans` was separated from whoever implemented,
  and the reviewing LLM was plausibly trained on `pytrans`'s public source and can
  neither partition its weights nor prove non-use. Demonstrable non-access — the core
  of a *guaranteed* clean-room — is **unprovable here**. A green review, and the
  absence of a similarity flag, is **not** evidence of non-copying.
- **Correlated blind spots.** Because the reviewer (and any LLM implementer) may be
  trained on the same corpus that includes `pytrans` and the cited papers, a
  similarity or correctness check by the LLM may **systematically fail to flag exactly
  the patterns it reproduces**. Its detection value is *additional and repeatable*,
  but it is **not statistically independent** of an LLM implementer, and it is weaker
  than an unrelated mechanical tool or human on precisely the copied-pattern case the
  role exists to catch.
- **Not legal counsel.** No legal opinion, no non-infringement / patent / trademark
  warranty; its sign-off is not a defence to an infringement claim.
- **Not ground truth.** It makes sign/factor errors and can confabulate equation
  numbers or closed forms; every claim is provisional until reproduced by an
  independent tool or human. It does not validate against experiment, nor judge
  whether the cited published equation is itself correct or lawfully obtained.
- **Non-deterministic and sampled.** Re-running the same prompt/inputs/model may yield
  a materially different verdict; checks are at sampled points and on symbolic forms,
  not exhaustive proofs, and it cannot run the Windows/macOS CI legs or arbitrary BLAS
  builds. `isinstance(x, FieldModel)` checks names only — not a conformance
  certificate.
- **No accountability or release authority.** It cannot mint the Zenodo DOI, sign or
  push the `v0.1.0` tag, or publish to PyPI; it retains no cross-session memory,
  cannot be held liable, and is not the signatory of record. **Ulrich Warring remains
  the accountable signatory** and counter-signs each record.

### Recording & re-trigger
The counter-signed record is FAIR-Reusable evidence of a **documented, citation-traced
derivation path** — it records where each formula comes from and that the declared
checks were run. It is **not** proof of the clean-room (non-access) property, and must
not be represented as establishing clean-room provenance or non-infringement (see
LIMITATIONS). A sign-off asserts nothing beyond its pinned `scope_commit` and
checksums. On any amendment — a diff to covered files, a bump of this card's minor
version, or a change to `CONTRACT_VERSION` — the reviewer regenerates a **stale list**
marking every affected record `STALE` and **blocks the corresponding Spike A / release
gate** until a fresh `IN_FORCE` (counter-signed) record exists.

---

## Spike A — architecture validation (the gate)

**A.0 Structure refactor (D5, D8).** No `isinstance` gating exists (audited). Define
the `PotentialEnergyModel` protocol **in structure** (unbound: `(positions, masses,
charges)`). Widen **all three** `HarmonicTrap` methods — `energy`, `gradient`,
`hessian` — to accept `(positions, masses, charges)`; behaviour identical, with a
docstring stating `charges` is accepted for protocol compliance and unused
(so no one reads it as a bug). **Scaling policy:** generic models take an explicit
`SolverScale`; automatic inference only where a **positive local stiffness can be
certified**; `HarmonicTrap` keeps its present automatic scaling (replacing the
`trap.wz` / `trap.omega/trap.wz` coupling). **AC:** James-1998 chain + `ModeConfig`
contract tests pass unchanged.

**A.1 One analytic Paul model — infinite linear Paul.** Canonical complex scalar
phasor (D9); derivatives DC→2, RF→3; documented clean-room derivation path.
**AC:** recovers the closed-form secular limit; Laplace residual under a
**scale-aware** threshold fixed before implementation; curl-consistent by
construction. *(Chosen as the single gate model — cleanest closed form.)*

**A.2 `ElectrodeBasis` + `FieldConfiguration` → `ConfiguredFieldModel` (D11).**
Per-electrode unit-voltage basis; linear composition; **exactly one RF frequency**
(declared). **AC:** superposition/linearity test; metadata invariants (φ_rf/Ω_rf
absent for `penning_field_only`; `b_field` absent for ordinary Paul; `b_field`
order-0 only).

**A.3 `PotentialEnergyModel` adapter (D8, structure-owned).** Species weighting
q²/(4mΩ²). **Machine-enforced Penning fence:** constructing an adapter from a
`penning_field_only` field **raises** (the fence ships in Spike A even though the
Penning *model* is post-gate). **AC:** Mg⁺ ≠ Ba⁺ wells from identical fields; fence
raises.

**A.4 Contract compliance harness (D6, D12).** Derivative consistency via
**analytic-coefficient or complex-step/polynomial oracles** (not naive finite
differences); curl/Laplace residuals; order-resolved checks (third-derivative
stability for RF); `regime` invariants; SemVer stamp present in the manifest.
**AC:** `HarmonicTrap` + A.1 model pass; a deliberately-broken stub fails.

**A.5 Round-trip — the gate.** `ConfiguredFieldModel` → `PotentialEnergyModel` →
`structure.equilibrium()` → `structure.normal_modes()` → **`dynamics` builds a
Lamb-Dicke parameter and one sideband Hamiltonian** (not mere object
instantiation), for ²⁵Mg⁺, ¹³⁸Ba⁺, mixed. For mixed species the **primary oracle
is a generalized-eigenproblem residual** unless a closed form is supplied.
**AC = SPIKE A GATE:** end-to-end green; frequencies match analytic limits.

---

## Post-gate v0.1.0 model set (before the release gate)
- **Hyperbolic (3-D) Paul** — analytic quadrupole.
- **Surface-electrode** — gapless plane, arbitrary planar polygons (House 2008;
  Wesenberg 2008). Documented derivation path (clean-room). **Electrode edges and
  singular boundaries are explicitly excluded from the validity domain.**
- **Penning — dedicated milestone**, a **separate `ConfiguredFieldModel`** outside
  the electrode-basis construction: static electric quadrupole + configurable
  uniform `B0`; `penning_field_only`; analytic ω_z / ω_± convenience oracle;
  enforced rejection by the scalar structure adapter. `FieldConfiguration` acquires
  a magnetic-configuration field, **or** Penning is declared a distinct configured
  model (preferred — B is not an electrode voltage).

---

## Release gate → `v0.1.0`
Full declared model set complete; FAIR code-level table met; DOI minted at tag.
Authorises the `v0.1.0` tag, PyPI publication, and the Zenodo DOI.

---

## Risk register
| Risk | Mitigation | Owner |
|------|------------|-------|
| RF phase convention (factor-of-2) | `rf_amplitude_convention` enum + tests at both conventions | Owner; LLM reviewer (advisory) |
| Arbitrary-polygon formula provenance | derivation path documented in the surface-electrode milestone; reviewer sign-off | Owner (+ human check of citations); LLM reviewer (advisory) |
| Polygon-edge singularities | edges/singular boundaries excluded from validity domain; documented | Owner; LLM reviewer (advisory) |
| AGPL proximity (pytrans) | clean-room; validation-only; neutral file interchange | Owner (+ counsel if needed); LLM reviewer (advisory) — no legal clean-room guarantee |
| Penning rotating-frame solver (deferred) | `regime` fence prevents misuse; tracked as OQ2 | Owner |
| Structure internal coupling (`trap.wz`) | addressed in A.0; backward-compat tests guard | Owner (structure repo) |
| Cross-repo version skew | contract-compatibility matrix + `CONTRACT_VERSION` checks | Owner; LLM reviewer (advisory) |
| Cross-platform numerical tolerance | scale-aware thresholds; CI on 3 OSes | Owner; LLM reviewer (advisory, local legs only) |

---

## Cross-repo handoffs (tracked in their own repos, not owned by this card)
- `iontrap-dynamics` README announces v0.6.0 vs pyproject 0.7.0 — fix upstream.
- `iontrap-structure` GitHub Pages PR open since June — triage upstream.

---

## Out of scope → Task Card v1.1-data (Spike B + FAIR-data)
Reference-repository scaffold (OQ3) + data-licence governance; import format (OQ5);
solid-harmonic fit + order-resolved certificate (D12 data path); cross-check vs
pytrans / originating simulation; FAIR-**data** DOI release; Penning
gyroscopic/rotating-frame solver (OQ2); multi-frequency RF. **BEM-dependent**
surface cases — finite electrode **thickness**, dielectrics, multilayers,
non-planar conductors — are distinct from finite planar **gaps**, for which an
analytic Schmied-2010 treatment is merely deferred.

---

## References
Deliberation log v1.0. House 2008 (PRA 78, 033402); Wesenberg 2008 (PRA 78,
063410); Schmied 2010 (NJP 12, 023038); Wang–Keith–Freericks 2013 (PRA 87,
013422). pytrans (AGPL-3.0) — validation reference only.
