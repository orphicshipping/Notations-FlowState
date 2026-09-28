"""Real FSRT object integration. No native execution is inferred from this gate."""
import numpy as np
import pytest
from set_lcm.schema import StateEstimate, ConstraintSet, Status
from set_lcm.bridge.polyglot import balance_uncertainty_inputs


def inputs(status=Status.OK):
    state=StateEstimate(t=1.,x=np.array([50.,50.]),P=np.eye(2),model_version='test',constraint_set_version='total',
        status=status,x_unprojected=np.array([52.,46.]),P_unprojected=np.array([[4.,3.],[3.,9.]]),
        residual_pre=np.array([-2.]),residual_post=np.array([0.]),correction=np.array([-2.,4.]),
        consistency_stat=1.,consistency_threshold=9.)
    constraint=ConstraintSet(version='total',A=np.array([[1.,1.]]),b=np.array([100.]),description='test',
                             b_var=np.array([1.]),row_units=('kg',))
    return state,constraint


def export(state,constraint,cross=None):
    return balance_uncertainty_inputs(state,constraint,state_ids=['tank-a','tank-b'],state_units=['kg','kg'],
        frame='two-tank/snapshot-1',state_scales=[1.,1.],row_scales=[1.],
        state_constraint_cross_covariance=np.zeros((2,1)) if cross is None else cross)


def test_explicit_state_rhs_dependence_and_uncorrected_residual():
    s,c=inputs(); before=s.x_unprojected.copy()
    p=export(s,c,np.array([[.5],[.25]]))
    assert p['case']['baseline']==[-2.]
    j=np.array(p['case']['jacobian_row_major']).reshape(1,3)
    cov=np.array(p['covariance_matrix'])
    assert (j@cov@j.T)[0,0]==pytest.approx(18.5)
    np.testing.assert_array_equal(s.x_unprojected,before)
    assert s.x.tolist()==[50.,50.]


def test_held_correction_is_not_hidden():
    s,c=inputs(Status.MODEL_INCONSISTENT)
    p=export(s,c)
    assert p['case']['baseline']==[-2.]
    assert p['case']['model']['digest']!=export(*inputs())['case']['model']['digest']


@pytest.mark.parametrize('status',[Status.INFEASIBLE,Status.NOT_CONVERGED])
def test_invalid_state_status(status):
    with pytest.raises(ValueError):export(*inputs(status))


def test_uncertain_a_refused():
    s,c=inputs()
    uncertain=ConstraintSet(version=c.version,A=c.A,b=c.b,description=c.description,
                            A_var=np.eye(2)*.01,row_units=('kg',))
    with pytest.raises(ValueError,match='coefficients'):export(s,uncertain)


def test_missing_units_refused():
    s,c=inputs(); c=ConstraintSet(version=c.version,A=c.A,b=c.b,description=c.description)
    with pytest.raises(ValueError,match='units'):export(s,c)


@pytest.mark.parametrize('cross',[np.zeros((1,2)),np.full((2,1),np.nan),np.ones((2,1),dtype=bool)])
def test_bad_cross_covariance(cross):
    with pytest.raises(ValueError):export(*inputs(),cross)


def test_no_invented_independence_default():
    s,c=inputs()
    with pytest.raises(TypeError):
        balance_uncertainty_inputs(s,c,state_ids=['a','b'],state_units=['kg','kg'],frame='test',state_scales=[1,1],row_scales=[1])


def test_existing_reconcile_result_is_consumed_without_reestimating():
    from set_lcm.lcm import reconcile
    _,c=inputs()
    state=reconcile(np.array([52.,46.]),np.array([[4.,3.],[3.,9.]]),c,mode='hard',hold=True,threshold=1.,stat=9.,t=1.,model_version='synthetic-two-tank-v1')
    p=export(state,c)
    assert p['case']['baseline']==[-2.]
    assert p['covariance_matrix'][0][:2]==[4.,3.]


def test_undeclared_model_identity_is_refused():
    state,constraint=inputs(); state.model_version=""
    with pytest.raises(ValueError,match="identifier"):
        export(state,constraint)
