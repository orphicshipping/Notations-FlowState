"""Chart covariance through the pinned JSPT law — the COMPARISON path, not the runtime one.

`AffineCoordinates._map_covariance` computes `T P T^T` locally in numpy and does not call
this. That is deliberate: the default suite is numpy-only so a JSPT axiom change cannot
silently rewrite every committed report, and a numpy-only suite cannot route its live chart
algebra through an optional extra. This module is what makes the two paths comparable —
`tests/test_jspt_adapter.py` and `tests/test_jspt_chart.py` carry the `jspt` marker and run
in CI's own `jspt-pin` job, which installs the pinned extra.

An earlier docstring here said `_map_covariance` "must call this". It never did, and the
requirement was withdrawn in `docs/JSPT_PIN.md`. Do not route the runtime through this
function to satisfy the old sentence: every report would then depend on an upstream fetch.
"""

from __future__ import annotations

from numpy.typing import ArrayLike


def map_covariance(matrix: ArrayLike, covariance: ArrayLike, *, inverse: bool = False):
    from sensitivity.coordinates import push_covariance

    return push_covariance(matrix, covariance, inverse=inverse)
