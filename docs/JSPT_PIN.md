# JSPT pin

A2-A5 live in JSPT. This repository wraps types; it does not own the law.

Pinned SHA: `c0a01c1a27f10b099ac200c7e83b0f03187ee4d2`
(resolved in `pyproject.toml` under the `jspt` extra, and recorded in `uv.lock`).

## What the pin buys, and what it does not

The adapter is `set_lcm.bridge.jspt.map_covariance` → `sensitivity.push_covariance`.
It is the **comparison** path, not the runtime path.

`AffineCoordinates._map_covariance` computes `T P T^T` locally, in numpy, with no import
of `sensitivity`. That is deliberate and it is the only arrangement consistent with the
next paragraph: a default suite that stays numpy-only cannot also route its live chart
algebra through an optional extra. The pin's job is to make the two paths comparable, so
a JSPT axiom change is caught by a failing comparison rather than by silently rewriting
every report that ever charted a covariance.

Earlier revisions of this file said `_map_covariance` "must use that function (no local
`T @ P @ T.T`)". It never did, and while the default suite is numpy-only it cannot. The
requirement is stated correctly above.

## How the comparison is actually run

`tests/test_jspt_chart.py` and `tests/test_jspt_adapter.py` carry the `jspt` marker and
`importorskip("sensitivity")`, so they skip on a numpy-only checkout and run when the
extra is installed:

```bash
uv sync --extra jspt
uv run --python 3.13 --dev pytest -q -o addopts= -m jspt
```

CI runs that as its own job (`jspt-pin` in `.github/workflows/tests.yml`), separate from
the unit gate, so a network failure fetching the extra cannot take the main suite down
with it — and so the pin is exercised rather than decorative.

## Divergence with CSE, open

CSE pins JSPT at `55d710e83e869682fc5efc5df1c553e5e09e9866`
(`validation/jspt-pin-v1.json`, `docs/jspt-pin-v1.md`), nine commits after the SHA above
on the same linear history. PLSR declares no JSPT pin file at all.

`push_covariance` is byte-identical between the two SHAs, so nothing numerical turns on
the difference today. It is still a divergence in a law the firm keeps under one owner,
and aligning it is a cross-repo decision, not a unilateral bump here. Earlier revisions
of this file asserted "CSE / Lyapunov / geodesic take this same SHA from commit one";
that is not the case and the sentence is withdrawn.

Keep `GaussianState`, masks, Joseph, and declaration here.
