"""Compare FSRT charts to the pinned JSPT law when the extra is installed."""
from __future__ import annotations

import numpy as np
import pytest

pytestmark = pytest.mark.jspt

pytest.importorskip("sensitivity")

from sensitivity.coordinates import push_covariance
from set_lcm.coordinates import AffineCoordinates
from set_lcm.invariant import GaussianState


def test_fsrt_push_matches_jspt_on_two_tank_scale_chart():
    p = np.array([[1.0, 0.2], [0.2, 1.5]])
    t = np.diag([1000.0, 1000.0])
    chart = AffineCoordinates(t, [0.0, 100.0])
    primed = chart.transform_state(GaussianState([40.0, 60.0], p))
    jspt = push_covariance(t, p, name="P")
    np.testing.assert_allclose(primed.covariance, jspt, atol=0.0, rtol=1e-12)


def test_exact_zero_direction_agrees_with_jspt():
    p = np.array([[0.0, 0.0], [0.0, 2.0]])
    t = np.diag([1000.0, 1000.0])
    chart = AffineCoordinates(t, [0.0, 0.0])
    primed = chart.transform_state(GaussianState([0.0, 1.0], p))
    jspt = push_covariance(t, p, name="P")
    np.testing.assert_allclose(primed.covariance, jspt)
    np.testing.assert_array_equal(primed.covariance[0], [0.0, 0.0])


# ---------------------------------------------------------------------------
# The constitution, not just the arithmetic.
#
# JSPT owns A2-A5 (docs/JSPT_PIN.md), and its docs/KERNEL.md fixes two constitutional
# constants: MAX_CONDITION_NUMBER = 1e12 and ROUND_TRIP_TOLERANCE = 1e-8. FSRT declares
# both again in set_lcm.coordinates because the default suite is numpy-only and cannot
# import `sensitivity` to read them.
#
# A re-declared constant is a fork the moment the owner moves it. Comparing the numbers
# agrees is what the tests above do; comparing the CONSTITUTION agrees is what a pin is
# actually for, because a loosened condition cap upstream would change which charts JSPT
# refuses while FSRT went on accepting them, and every arithmetic comparison here would
# still pass.
# ---------------------------------------------------------------------------

from sensitivity import MAX_CONDITION_NUMBER as JSPT_MAX_CONDITION_NUMBER
from sensitivity import ROUND_TRIP_TOLERANCE as JSPT_ROUND_TRIP_TOLERANCE

from set_lcm import coordinates as _coordinates


def test_the_declared_condition_cap_is_the_pinned_jspt_one():
    assert _coordinates.MAX_CONDITION_NUMBER == JSPT_MAX_CONDITION_NUMBER


def test_the_declared_round_trip_tolerance_is_the_pinned_jspt_one():
    assert _coordinates.ROUND_TRIP_TOLERANCE == JSPT_ROUND_TRIP_TOLERANCE
