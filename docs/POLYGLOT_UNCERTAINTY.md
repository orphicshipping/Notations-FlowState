# Native balance-residual uncertainty

The new `set_lcm.bridge.polyglot.balance_uncertainty_inputs` adapter reads the
existing unprojected StateEstimate and a ConstraintSet. It does not estimate,
reconcile or hide a held correction. The original model status, epoch and
relevant input arrays are bound into a new, explicitly scoped input digest.

For r = A x - b, the exported coordinates are z = (x, b), and J = [A, -I].
The full covariance is [[P_x, C_xb], [C_xb.T, P_b]]. The state/RHS cross block
is a mandatory argument: the adapter never infers independence. Uncertain A,
missing row units, invalid states and more than eight joint coordinates are
refused. MODEL_INCONSISTENT is retained, not filtered out.

The export is `notation.domain-uncertainty-inputs.v1`. In the companion Terminal
PR #40, `ciw.polyglot_uncertainty.from_domain(export)` binds it to the existing
covariance artifact validator. `execute(problem, provider='cpp' or 'julia',
bindings=...)` then composes the approved Rust-supervised native affine profile
to evaluate J C J^T, with a separate rational reference check. No CIW dependency
is introduced into FSRT, and no FSRT operation or provider pin is renamed.

The consumer owns joint PSD/axis/unit validation. This adapter exposes supplied
declarations; exporting a matrix is not a statement that its joint covariance
is valid. Retain the original state and constraint records alongside the export.
The result is not a consistency probability, fault label, field calibration,
physical validation, observation, or new state. Source evidence identifiers must
be complete SHA-256 content IDs before the Terminal accepts them.

Run `python -m pytest -q -o addopts= tests/test_polyglot.py` to exercise the real
FSRT types and existing reconcile output. This producer gate is distinct from
the Terminal's live C++/Julia execution gate. All examples in these tests are
synthetic; no independent field observations have been introduced.
