# SPDX-License-Identifier: MIT
"""Cross-package contract for the iontrap-fields <-> iontrap-structure seam.

Seam ownership (frozen deliberation D8 + seam-ownership amendment):
  * FieldModel and the concrete ConfiguredFieldModel are owned HERE (iontrap-fields).
  * PotentialEnergyModel -- the species-aware, structure-owned adapter -- lives in
    iontrap-structure. iontrap-fields MUST NOT acquire a runtime dependency on
    iontrap-structure; structure depends on fields (optionally, via a `fields`
    extra) using structural typing.

The field layer is species-agnostic (D3, D9). The complex RF *scalar* phasor is
canonical: the RF electric field and its derivatives are obtained as -grad phi_rf,
guaranteeing curl consistency by construction within the electroquasistatic regime.
"""
from __future__ import annotations

from typing import Literal, Protocol, runtime_checkable

from numpy.typing import NDArray
import numpy as np

# Contract declared stable at first release (D6). MAJOR = wire/shape change;
# MINOR = additive/compatible; PATCH = clarification.
CONTRACT_VERSION = "1.0.0"

Regime = Literal["paul_pseudopotential", "electrostatic", "penning_field_only"]
RFAmplitudeConvention = Literal["peak", "rms"]


@runtime_checkable
class FieldModel(Protocol):
    """Species-agnostic field emitter. Implemented by ConfiguredFieldModel (D11, Spike A).

    Derivative orders (D9): DC needs order 2 (Hessian of the energy downstream);
    the RF pseudopotential Hessian needs phi_rf through order 3.

    Regime invariants (D8, machine-enforced downstream):
      * ``penning_field_only``: ``phi_rf`` raises; ``b_field`` is present.
      * ordinary Paul: ``b_field`` returns None / is absent.
    ``b_field`` carries an ``order`` parameter for forward compatibility; v0.1.0
    supports order 0 (uniform B) only -- spatial B (gradients, mirrors) is deferred.
    """

    regime: Regime
    rf_amplitude_convention: RFAmplitudeConvention
    contract_version: str

    def phi_dc(self, positions: NDArray[np.float64], order: int = 2): ...
    def phi_rf(self, positions: NDArray[np.float64], order: int = 3): ...
    def b_field(self, positions: NDArray[np.float64], order: int = 0): ...
