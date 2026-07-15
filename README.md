# iontrap-fields

**Quasistatic electromagnetic fields and pseudopotentials for trapped-ion traps** —
the field *substrate* beneath [`iontrap-structure`](https://github.com/uwarring82/iontrap-structure),
which in turn feeds [`iontrap-dynamics`](https://github.com/uwarring82/iontrap-dynamics).

> **Status: M0 bootstrap (`0.0.0.dev0`).** The repository exists so development can
> begin under version control; the analytic field models and the round-trip to
> `structure`/`dynamics` are Spike A. `v0.1.0` is **release-gated** on the analytic
> round-trip and the declared model set — see the task card.

## Role in the stack

    iontrap-fields  -->  iontrap-structure  -->  iontrap-dynamics
    (E/B fields,          (equilibria,             (spin-motion
     species-agnostic)     normal modes)            dynamics)

The field layer is **species-agnostic**: it emits the DC scalar potential, the
complex RF scalar phasor, and (for Penning) a static magnetic field, with
derivatives. Species weighting (charge, mass, RF frequency) is applied downstream
in `structure`. See `logbook.md` for the development narrative and decision trail,
and the task card in `taskcards/` for milestones and rationale. (The frozen
*deliberation log v1.0* is the internal source of truth behind decisions D1-D12; it
is referenced throughout but is not distributed with this repository.)

## Install (development)

```bash
pip install -e ".[dev]"
```

Licence: MIT. The field models are **independently implemented from published
methods** — a documented best-effort clean-room *discipline*, not a legal non-access
guarantee. No field models are implemented yet; the first lands in Spike A (see the
task card).
