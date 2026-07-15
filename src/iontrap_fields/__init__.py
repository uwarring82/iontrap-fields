# SPDX-License-Identifier: MIT
"""iontrap-fields — quasistatic EM fields and pseudopotentials for trapped-ion traps.

The field substrate beneath iontrap-structure. Species-agnostic by design (D3):
emits phi_dc, the complex RF scalar phasor, and (Penning) a static B, with
derivatives. Species weighting is applied downstream in iontrap-structure.
"""
from __future__ import annotations

from .contracts import (
    CONTRACT_VERSION,
    FieldModel,
    Regime,
    RFAmplitudeConvention,
)

__all__ = ["CONTRACT_VERSION", "FieldModel", "Regime", "RFAmplitudeConvention"]
