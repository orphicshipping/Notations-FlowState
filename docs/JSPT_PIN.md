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

## Three pins, one law — open

| Repo | Pinned SHA | Declared in |
|---|---|---|
| FSRT (this repo) | `c0a01c1a` | `docs/JSPT_PIN.md`, `pyproject.toml`, `uv.lock` |
| PLSR | `b957f701` | `results/cross_reference.md:5` — a generated report |
| CSE | `55d710e8` | `validation/jspt-pin-v1.json`, `docs/jspt-pin-v1.md` |

All three lie on the same linear history, oldest to newest in that order:
`git rev-list --count c0a01c1..55d710e` is **6**, and `b957f70` is the fifth of those six.

Two things diverge, not one. The **SHA**: three consumers of one law, three values. And
the **place**: a machine-readable validation artifact (CSE), prose (here), and a generated
results file (PLSR). Only CSE's can be read by a tool.

`push_covariance` is byte-identical across all three, so nothing numerical turns on it
today. Aligning the SHA is a cross-repo decision, not a unilateral bump here; emitting
this pin as a `validation/jspt-pin-v1.json` in CSE's schema is not, and is the cheaper
half.

Earlier revisions of this file asserted "CSE / Lyapunov / geodesic take this same SHA from
commit one". That is not the case and the sentence is withdrawn.

Keep `GaussianState`, masks, Joseph, and declaration here.
