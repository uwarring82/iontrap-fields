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
in `structure`. See `logbook.md` for the development narrative and the decision
trail, and the deliberation log for the rationale (decisions D1-D12).

## Install (development)

```bash
pip install -e ".[dev]"
```

Licence: MIT (clean-room; implemented from published methods).
