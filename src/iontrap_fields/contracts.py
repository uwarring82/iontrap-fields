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

from enum import Enum
from typing import Protocol, runtime_checkable

from numpy.typing import NDArray
import numpy as np

# Contract version (D6). MAJOR = wire/shape change; MINOR = additive/compatible;
# PATCH = clarification.
#
# NOTE (M0): CONTRACT_VERSION pins the *enum / regime / metadata* surface defined
# below. The return-array layout of phi_dc / phi_rf / b_field is PROVISIONAL at M0
# (honestly annotated; exact shape + derivative-stacking documented as TBD) and is
# finalized in Spike A (A.1-A.4). Finalizing it there may warrant a version bump.
CONTRACT_VERSION = "1.0.0"


class Regime(str, Enum):
    """Physical regime a field model operates in (D2, D8)."""

    PAUL_PSEUDOPOTENTIAL = "paul_pseudopotential"
    ELECTROSTATIC = "electrostatic"
    PENNING_FIELD_ONLY = "penning_field_only"


class RFAmplitudeConvention(str, Enum):
    """Whether an RF amplitude is specified as peak or rms (the factor-of-2 risk)."""

    PEAK = "peak"
    RMS = "rms"


@runtime_checkable
class FieldModel(Protocol):
    """Species-agnostic field emitter. Implemented by ConfiguredFieldModel (D11, Spike A).

    Derivative orders (D9): DC needs order 2 (Hessian of the energy downstream);
    the RF pseudopotential Hessian needs phi_rf through order 3.

    Regime invariants (D8; machine-enforced downstream in the structure adapter /
    Penning fence, A.3 -- not in this package):
      * ``penning_field_only``: ``phi_rf`` raises; ``b_field`` returns a field.
      * ordinary Paul (``paul_pseudopotential`` / ``electrostatic``): ``b_field`` is
        present but returns ``None`` (no static B).
    ``b_field`` carries an ``order`` parameter for forward compatibility; v0.1.0
    supports order 0 (uniform B) only -- spatial B (gradients, mirrors) is deferred.

    Return layout is PROVISIONAL at M0 (see the CONTRACT_VERSION note): each method
    returns the potential/field and its spatial derivatives up to ``order``; the
    exact array shape and derivative-stacking convention are fixed in Spike A.
    """

    regime: Regime
    rf_amplitude_convention: RFAmplitudeConvention
    contract_version: str

    def phi_dc(self, positions: NDArray[np.float64], order: int = 2) -> NDArray[np.float64]:
        """Real DC scalar potential and its spatial derivatives up to ``order``."""
        ...

    def phi_rf(self, positions: NDArray[np.float64], order: int = 3) -> NDArray[np.complex128]:
        """Complex RF scalar phasor and its derivatives up to ``order``.

        Raises for the ``penning_field_only`` regime (no RF).
        """
        ...

    def b_field(
        self, positions: NDArray[np.float64], order: int = 0
    ) -> NDArray[np.float64] | None:
        """Static magnetic field (order 0 in v0.1.0); ``None`` for ordinary Paul."""
        ...
