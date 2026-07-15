# Task Card v1.1 — `iontrap-fields`

| | |
|---|---|
| **Card ID** | ITF-TC-001 |
| **Target repo** | `github.com/uwarring82/iontrap-fields` |
| **Depends on** | `iontrap-structure` (consumer of the fields seam), `iontrap-dynamics` (end of chain) |
| **Owner** | *assign* |
| **Clean-room reviewer** | *assign* (signs off derivation paths + the 1.0 audit) |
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
`RFAmplitudeConvention` enums + `CONTRACT_VERSION = "1.0.0"`), CI matrix
(3.11/3.12 × Linux/macOS/Windows; ruff + `mypy --strict` + pytest), `logbook.md`,
`CHANGELOG.md`. Package imports; contract smoke tests green.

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
| RF phase convention (factor-of-2) | `rf_amplitude_convention` enum + tests at both conventions | *assign* |
| Arbitrary-polygon formula provenance | derivation path documented in the surface-electrode milestone; reviewer sign-off | *assign* |
| Polygon-edge singularities | edges/singular boundaries excluded from validity domain; documented | *assign* |
| AGPL proximity (pytrans) | clean-room; validation-only; neutral file interchange | *assign* |
| Penning rotating-frame solver (deferred) | `regime` fence prevents misuse; tracked as OQ2 | *assign* |
| Structure internal coupling (`trap.wz`) | addressed in A.0; backward-compat tests guard | *assign* |
| Cross-repo version skew | contract-compatibility matrix + `CONTRACT_VERSION` checks | *assign* |
| Cross-platform numerical tolerance | scale-aware thresholds; CI on 3 OSes | *assign* |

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
