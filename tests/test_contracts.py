# SPDX-License-Identifier: MIT
"""Smoke tests for the M0 contract surface. The full compliance harness is Spike A."""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from iontrap_fields import (
    CONTRACT_VERSION,
    FieldModel,
    Regime,
    RFAmplitudeConvention,
)


def test_contract_version_is_stable() -> None:
    assert CONTRACT_VERSION == "1.0.0"


def test_regime_members() -> None:
    assert {r.value for r in Regime} == {
        "paul_pseudopotential",
        "electrostatic",
        "penning_field_only",
    }


def test_rf_amplitude_convention_members() -> None:
    assert {c.value for c in RFAmplitudeConvention} == {"peak", "rms"}


class _StubField:
    """Minimal structural FieldModel for the M0 conformance smoke test."""

    regime = Regime.ELECTROSTATIC
    rf_amplitude_convention = RFAmplitudeConvention.PEAK
    contract_version = CONTRACT_VERSION

    def phi_dc(self, positions: NDArray[np.float64], order: int = 2) -> NDArray[np.float64]:
        return np.zeros_like(positions)

    def phi_rf(self, positions: NDArray[np.float64], order: int = 3) -> NDArray[np.complex128]:
        raise NotImplementedError("electrostatic regime has no RF")

    def b_field(self, positions: NDArray[np.float64], order: int = 0) -> None:
        return None


def test_stub_is_structural_fieldmodel() -> None:
    assert isinstance(_StubField(), FieldModel)


def test_bare_object_is_not_fieldmodel() -> None:
    assert not isinstance(object(), FieldModel)
