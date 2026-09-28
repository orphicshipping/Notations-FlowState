# Fluid State Reconstruction Testbed in the Notation Systems stack

Notation Systems develops computational instrumentation and evidence infrastructure for industrial and cyber-physical systems.
**Fluid State Reconstruction Testbed (FSRT)** owns supported **fluid-state
estimation, balance residuals and guarded reconciliation**.
[Notations Engineering Terminal (NET)](https://github.com/giasonpooni/Notations-Engineering-Terminal)
is the programmable scientific controller when FSRT participates in a composed
investigation. NET's existing Python package and session remain `ciw`; FSRT's
import remains `set_lcm` and its installable project remains
`fluid-state-reconstruction-testbed`.

The [stack map](https://github.com/giasonpooni/Notations-Engineering-Terminal/blob/main/docs/STACK.md)
locates components and distinguishes implemented paths from specifications.
The [NET controller decision](https://github.com/giasonpooni/Notations-Engineering-Terminal/blob/2dcdfe1b793ec97bf034442c0195db41df8209f2/docs/NET_CONTROLLER_BOUNDARY.md)
is pinned to the companion architecture review, not an approved runtime pin.

## Relationship to NET

| NET owns | FSRT owns |
| --- | --- |
| Investigation/session state, typed composition, supported operation selection and dispatch. | Supported fluid models, estimator mathematics, balance equations and domain eligibility. |
| Calibration/source bindings, input assembly, retained execution/result dependencies and comparison. | Gaussian updates, physical-balance residuals, consistency statistics, guarded correction and covariance. |
| Inspection, explicit replay requests and exact source/runtime bindings. | Native numerical/model refusals, correction status and the meaning and limits of diagnostic conclusions. |
| Routing supported results to separately qualified representations or downstream instruments. | Fault-distinguishability and measurement-design calculations where the selected FSRT workflow actually supports them. |

**NET controls; specialist repositories compute; GSC represents; ESM governs evidence.**
FSRT is a specialist alongside CSE and CSR, not a peer controller above NET and
not a kernel copied into `ciw`. Its standalone experiments remain supported
within their existing scope. The catalogue is additive: RCI, JSPT and other
instruments retain their roles. The historical `set_lcm` namespace does not
merge this project with a separate reconciliation or estimator-evaluation
repository. FSRT is not a general CFD/PDE solver or central inference service.

## Current boundary: an existing adapter, not a new integration claim

| Property | Scope |
| --- | --- |
| Implementation | Executable experimental fluid toolkit. |
| NET connection | Existing pinned `fsrt.tank-reconstruct.v1` and `fsrt.tank-reconstruct.v2` snapshot operations; bounded covariance/replay workflows. |
| Snapshot input | One simultaneous two-reservoir mass observation in kg, its full channel covariance, a declared prior and independently declared total. |
| Snapshot output | Original calibrated observations, unprojected posterior, resulting estimate, residuals, correction/model diagnostics and declared assumptions. |
| Additive v2 output | Ordered observation, prior, declared-total, innovation, posterior and reconciled covariance artifacts and provenance. |
| Broader standalone scope | Supported fluid experiments, replay, fault-distinguishability and measurement-design studies; not automatically exposed by the snapshot adapter. |
| New integration targets | Typed algebra resolution, broader model-specific adapters and a retained-result GSC view boundary; not implemented by this document. |

The [existing adapter contract](CIW_ADAPTER.md) is authoritative for request
fields, covariance semantics and refusal codes. It uses the existing worker:

```text
NET / ciw registered operation and pinned runtime
    -> python -m set_lcm.bridge.ciw
    -> FSRT's existing KalmanFilter.ingest / consistency_stat / reconcile
    -> retained estimate, residuals, covariance and diagnostics in NET
```

NET verifies the approved source/runtime binding. FSRT does not select a new
pin or repeat upstream RCI calibration. The NET
[adapter guide](https://github.com/giasonpooni/Notations-Engineering-Terminal/blob/177b8f000df791d33ec612d80c1b81c4f681e306/docs/ADAPTERS.md)
and [covariance guide](https://github.com/giasonpooni/Notations-Engineering-Terminal/blob/177b8f000df791d33ec612d80c1b81c4f681e306/docs/COVARIANCE.md)
document the RCI -> FSRT -> JSPT workflow; these links pin the reviewed
documentation rather than upgrading its provider dependencies.

The snapshot performs no temporal prediction and refuses multiple timestamps.
A new fluid topology, reservoir dynamics, cooling-manifold model or sensor-layout
study needs an explicit supported operation and its own acceptance evidence.
Do not squeeze an unsupported model into the two-mass input shape or register
the whole standalone suite by implication. FSRT's pinned Python subprocess
remains valid; the NET hierarchy does not require a Rust, Julia or C++ port.

## Retain the distinction between computation and physical outcome

A residual identifies disagreement under a model; it does not uniquely identify
a faulty sensor or validate that model. NET must retain these existing cases:

| Existing outcome | Required interpretation |
| --- | --- |
| Successful computation with an adequate balance | A conditional result under the declared model and uncertainties; not sensor-health certification. |
| `physical_model_disagreement` with correction held | Keep the unprojected state/covariance and disagreement. `status: ok` is computational success, not physical acceptance. |
| `confounded_or_unidentifiable` | Retain ambiguity; do not choose a faulty sensor, leak or omitted process on the operator's behalf. |
| Protocol/model/numerical refusal | Retain the applicable NET execution/refusal record according to the existing runner boundary; the worker returns no successful `data`. |
| Missing observation | Preserve `null` and the false mask. A posterior estimate is not a replacement observation. |

The existing one-sided balance-disagreement gate remains an FSRT diagnostic,
not a substitute for NIS/NEES qualification, two-sided coverage or independent
verification. No new threshold, feedback policy, correction permission or
status enum is introduced here. A disagreement cannot be hidden by forcing
reconciliation, and a numerically valid estimate does not grant pump/valve
control or canonical state admission. ESM review/admission/release and any
physical execution authorization remain separate decisions.

## Preserve covariance meaning, not just matrix entries

The snapshot supports full within-observation correlation. Its prior,
observations and declared total are assumed mutually independent; v2 requires
explicit Boolean declarations and refuses unsupported dependence. Shared
calibration inside the two-channel observation can be represented by its
joint covariance. Cross-covariance with the prior or declared total, and
cross-time covariance, are outside this operation's contract.

NET must not invent those independence declarations, drop off-diagonal terms
or substitute zero uncertainty to make an incompatible request fit. Preserve
quantity/source order, units, `reservoir2.mass` frame meaning, reference values,
physical sample/arrival time, evidence IDs and shared-dependency metadata.
Keep all six covariance stages and their separate identities. When correction
is held, posterior and reconciled numbers may be equal without becoming the
same stage. Innovation axes contain only the present observations.

Singular observation covariance is refused by the existing estimator boundary.
A rank-deficient reconciled PSD covariance can be valid, for example with an
exact declared total. NET or GSC must not apply a blanket positive-definite
rule to every output or repair a refused covariance. Existing numerical
validation tolerances and v1/v2 semantics remain unchanged. Covariance lineage
does not establish field calibration or independence of physical evidence.

## Algebra, representation and cross-instrument handoffs

The proposed NET declaration `N = <S, Delta, T, C, I, E, Q, R>` applies without
moving FSRT mathematics into NET. Bind `S` to the declared model/prior and
retained observations; `Delta` names a supported candidate change; `T` resolves
to an actual registered FSRT operation. Constraints and invariants name the
applicable physical balance and checks; evidence and quality preserve source,
covariance and applicability; `R` requests a separately supported view.
This is a notation mapping, not newly executable syntax.

```text
Existing: RCI-calibrated observations -> NET -> pinned FSRT -> NET retained result
Existing optional continuation: named retained v2 covariance -> pinned JSPT
Target: permitted retained FSRT result -> explicit GSC adapter -> supported views
Target return path: GSC selection/variation intent -> NET validation and dispatch
```

GSC may display supplied observations versus estimates, covariance, residuals
and held/refused outcomes. It must not recompute the balance, rerun FSRT,
select a fault explanation or infer continuous fields or geographic positions
from a two-reservoir record. Schema support alone does not establish a mounted
browser view. Shared selection and variation intents go through NET; local
camera changes remain local. Selection or preview must not implicitly execute
an estimator. Public views require deliberately published artifacts.

A BIM association needs an explicit asset/model mapping and domain-appropriate
evidence conditioning; an FSRT estimate is not automatically BIM field evidence
or an accepted as-built disposition. A CSR handoff needs a supported geometry
and observation model; reservoir-mass covariance is not starting-pose
covariance. These are typed composition requirements, not delivered adapters.

## Extension and validation gates

Finish and verify the already assigned pilot before broadening this boundary.
Extend the existing session, registry and record formats rather than creating
parallel orchestration or evidence storage.

| Gate | Evidence required for a future extension |
| --- | --- |
| Existing path regression | Real pinned v1/v2 provider, correlated observations, missing-channel case, held correction and explicit refusals; preserve existing reference results and pins. |
| Typed input and uncertainty | Reject incorrect order, units, timestamps, bindings and unsupported dependence without repairing data or manufacturing declarations. |
| Retention and replay | Provider-free inspection, explicit replay with new execution identities, original history retained and no silent substitution of the latest runtime. |
| GSC result/intent adapter | Exact result/covariance/status bindings preserved; unsupported views explicit; selection causes no scientific execution and only NET dispatches. |
| Broader fluid operation | A declared model/topology and observation contract, independent numerical/reference checks and explicit limits; field claims need separate measurement evidence. |

This change is documentation only. It adds no provider, operation ID, schema,
parser, runtime pin, scientific test result, hardware authority or deployment.
The tests and numerical reports already in the repository were not rerun by
writing this document. Existing licences, package identities, synthetic/real
source distinctions and historical numerical records remain unchanged.

## Interoperability

Integrations use the component's documented contract and an explicit adapter. They preserve source observations, ordered quantities, units, coordinate/frame meaning, time semantics, missingness and declared uncertainty where applicable. An unimplemented field or conversion must be reported as unsupported rather than silently inferred.

Evidence identity names the source record; operation identity names the versioned computation; execution identity names an invocation; result identity names its output; verification identity names a scoped check. These are integration requirements, not a claim that every standalone repository already implements all five record types.

Display names and repository locations do not rename packages, schemas, operation IDs, retained corpus keys or historical runtime pins. CIW integrations use the exact source revisions named in its runtime manifests and operating guides; a provider's current default branch is not a substitute for that binding. Published numerical records retain their original run scope.

## Technical references

- [Overview and runnable instructions](../README.md)
- [docs/CAPABILITIES.md](CAPABILITIES.md)
- [docs/CIW_ADAPTER.md](CIW_ADAPTER.md)
- [docs/METHODS.md](METHODS.md)

Private customer state, deployment configuration and calibration knowledge are outside this public component description. Applicable repository licenses and source-data rights remain controlling; a shared stack identity is not a license grant or a change of repository visibility.
