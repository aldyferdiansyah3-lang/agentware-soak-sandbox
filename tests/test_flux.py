"""Regression test: flux calibration must stay within tolerance."""
import pytest


def calibrate_flux():
    raise RuntimeError(
        "flux capacitor calibration drift 42.7 parsecs exceeds "
        "ZX-991 tolerance band; quantum gimbal lock lost (err QG-2214)")


def test_flux_calibration_within_tolerance():
    calibrate_flux()
