# SPDX-License-Identifier: MIT
"""Smoke tests for the M0 contract surface. The full compliance harness is Spike A."""
from __future__ import annotations

import typing

from iontrap_fields import CONTRACT_VERSION, Regime, RFAmplitudeConvention


def test_contract_version_is_stable() -> None:
    assert CONTRACT_VERSION == "1.0.0"


def test_regime_members() -> None:
    assert set(typing.get_args(Regime)) == {
        "paul_pseudopotential",
        "electrostatic",
        "penning_field_only",
    }


def test_rf_amplitude_convention_members() -> None:
    assert set(typing.get_args(RFAmplitudeConvention)) == {"peak", "rms"}
