"""Export a pre-correction balance residual and its explicitly joint uncertainty.

No estimator, reconciliation, fault attribution or native process runs here.
"""
from __future__ import annotations

import hashlib
import json
import math
from numbers import Real
import numpy as np
from set_lcm.schema import StateEstimate, ConstraintSet, Status


def _array(value, shape):
    raw = np.asarray(value)
    if raw.shape != shape or raw.dtype.kind not in 'fiu' or not np.isfinite(raw).all():
        raise ValueError('Require finite real arrays with the declared shape')
    return np.array(raw, dtype=float, copy=True)


def _text(value):
    if type(value) is not str or not 1 <= len(value) <= 256 or not value.isprintable():
        raise ValueError('Declare a bounded printable identifier or unit')
    return value


def balance_uncertainty_inputs(state: StateEstimate, constraint: ConstraintSet, *,
    state_ids, state_units, frame, state_scales, row_scales,
    state_constraint_cross_covariance, evidence_ids=()):
    """Use z=(unprojected state, constraint RHS), J=[A,-I], with all cross blocks.

    Cross-covariance is mandatory: zeros explicitly declare independence. A is
    exact in this interface; uncertain coefficients are refused, not dropped.
    """
    if not isinstance(state, StateEstimate) or not isinstance(constraint, ConstraintSet):
        raise ValueError('Require the existing FSRT StateEstimate and ConstraintSet')
    if state.status not in (Status.OK, Status.SKIPPED, Status.MODEL_INCONSISTENT):
        raise ValueError('Infeasible or unconverged state cannot produce this case')
    if constraint.A_var is not None:
        raise ValueError('Uncertain constraint coefficients need a different joint model')
    a = np.asarray(constraint.A)
    if a.ndim != 2:
        raise ValueError('Declare a matrix for A')
    m, n = a.shape
    if not 1 <= m <= 8 or not 1 <= n or n+m > 8:
        raise ValueError('Joint state/RHS exceeds the eight-coordinate native budget')
    if constraint.row_units is None:
        raise ValueError('Constraint row units must be declared')
    ids, units = list(state_ids), list(state_units)
    if len(ids) != n or len(units) != n or len(set(ids)) != n:
        raise ValueError('State axes must be unique, ordered and complete')
    for value in ids+units+[frame, state.model_version, constraint.version]:
        _text(value)
    sx, sy = list(state_scales), list(row_scales)
    if len(sx) != n or len(sy) != m:
        raise ValueError('Scale dimensions differ')
    for scale in sx+sy:
        if isinstance(scale, (bool, np.bool_)) or not isinstance(scale, Real) or not math.isfinite(scale) or not 1e-100 <= scale <= 1e100:
            raise ValueError('Scales must be finite positive real values')
    a = _array(a,(m,n)); b = _array(constraint.b,(m,))
    x = _array(state.x_unprojected,(n,)); px = _array(state.P_unprojected,(n,n))
    pb = np.zeros((m,m)) if constraint.b_cov is None else _array(constraint.b_cov,(m,m))
    cross = _array(state_constraint_cross_covariance,(n,m))
    if isinstance(state.t,(bool,np.bool_)) or not isinstance(state.t,Real) or not math.isfinite(state.t):
        raise ValueError('State epoch must be finite')
    snapshot = {'schema':'fsrt.unprojected-balance-inputs.v1', 't':float(state.t),
        'state_model':state.model_version, 'constraint_version':constraint.version, 'status':state.status.value,
        'state':x.tolist(),'state_covariance':px.tolist(), 'a':a.tolist(),'b':b.tolist(),
        'b_covariance':pb.tolist(),'cross_covariance':cross.tolist()}
    raw=json.dumps(snapshot,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    model_digest='sha256:'+hashlib.sha256(raw).hexdigest()
    rhs_ids=[f'constraint-rhs/{i}' for i in range(m)]
    if set(ids)&set(rhs_ids):
        raise ValueError('State and constraint identities collide')
    case={'schema':'notation.linear-map.v1',
        'model':{'owner':'Fluid-State-Reconstruction-Testbed','kind':'unprojected-balance-residual.v1','digest':model_digest},
        'frame':frame,
        'inputs':[{'id':k,'unit':unit,'scale':float(s)} for k,unit,s in zip(ids+rhs_ids,units+list(constraint.row_units),sx+sy)],
        'outputs':[{'id':f'balance-residual/{i}','unit':unit,'scale':float(sy[i])} for i,unit in enumerate(constraint.row_units)],
        'baseline':(a@x-b).tolist(),'jacobian_row_major':np.concatenate((a,-np.eye(m)),axis=1).ravel().tolist(),
        'delta':[0.]*(n+m),'claim_scope':'first-order-mean-response-only','covariance':'not_propagated','may_authorize':False}
    return {'schema':'notation.domain-uncertainty-inputs.v1','case':case,
        'covariance_matrix':np.block([[px,cross],[cross.T,pb]]).tolist(),
        'source_evidence_ids':list(evidence_ids),'source_covariance_ids':[],
        'assumptions':['Original unprojected state is used, including when correction was held.',
                       'A is declared exact; state/RHS dependence is supplied explicitly.',
                       'CIW validates the full joint covariance before native execution.',
                       'Residual covariance is not fault attribution, calibration or a new state estimate.']}
