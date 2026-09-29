# Notations FlowState

**Estimate fluid-network state and check measurements against declared physical balances.**

[Try it](#try-it) · [Examples and research history](DEVELOPMENT_REFERENCE.md#explore-the-examples) · [Usage](docs/USAGE.md) · [Methods](docs/METHODS.md) · [Limits](docs/CAPABILITIES.md)

A reservoir's storage, incoming flow and outgoing flow should support a declared balance. When they do not, FlowState retains the disagreement and the evidence needed to investigate it. An alarm is not, by itself, identification of a broken sensor.

```text
observations + model → state estimate → balance residual
                                      ↓
                         correction permitted or held
                                      ↓
                       original estimate and result retained
```

## Notation Systems

**Frontier Tooling and Instrumentation for Digital Futures.** We develop computational instruments and operational tooling connecting scientific methods, specialized computation and human expertise.

[Notations Systems Terminal](https://github.com/giasonpooni/Notations-Systems-Terminal) coordinates supported work. FlowState retains its estimation, conservation and covariance mathematics. ESM/State Ledger retains evidence admission; Cartesian Graphics develops interactive worlds, simulation technology and digital IP with separate creative state and approval. [Organization profile](https://github.com/giasonpooni/Notations-Systems-Terminal/blob/b41b84922d4963a9206202029afd1e78b9451f9c/PUBLIC_POSITIONING.md).

## Instrument and scope

The scientific provider remains **Fluid State Reconstruction Testbed / FSRT**, distribution `fluid-state-reconstruction-testbed`, import `set_lcm`. The friendly `flow.reconstruct` target does not rename existing CIW operations or register a new alias.

This is measurement-based state estimation and guarded balance reconciliation, **not CFD, volumetric reconstruction, NeRF/3DGS or a game-fluid renderer**. Supported workflows retain pre-correction estimates, uncertainty, residuals and correction status. Scientific validity depends on the supplied model, timing and measurement assumptions.

## Try it

Use uv with Python 3.13 and the frozen project dependencies:

```sh
git clone https://github.com/giasonpooni/Notations-FlowState.git
cd Notations-FlowState
uv run --frozen --python 3.13 python examples/quickstart.py
```

The offline example uses two tanks with a declared total of 100 kg. A small disagreement is reconciled; a large disagreement is flagged and correction held. Inputs are synthetic and no network call is required. Python 3.12/3.13 and NumPy support are documented in the existing reference.

## Explore the examples

Start with [camera/gauge uncertainty](results/camera_baseline.md), [invariant filtering](results/invariant_layer.md), and [fluid fault scenarios](results/fluid_baseline.md). The [complete experiment catalogue](DEVELOPMENT_REFERENCE.md#explore-the-examples) also retains NOAA/USGS replay, confounding, sensor-design and uncertain-relation studies.

Historical results remain tied to their stated source revisions and assumptions. This documentation does not rerun them, independently validate their physical interpretation or turn synthetic ground truth into field evidence.

## Terminal boundary

The [existing CIW subprocess adapter](docs/CIW_ADAPTER.md) is narrower than the research toolkit: one simultaneous two-reservoir snapshot with full channel covariance, original observations and explicit refusals. Its additive v2 carries covariance provenance and innovation/posterior/reconciled artifacts without changing v1 science.

Existing `ciw`, `set_lcm.bridge.daf`, `daf`, observation IDs, operation contracts and historical pins remain unchanged. A source-pin reference is not a claim that a new revision has been qualified.

## Research profile

**Question:** when do model constraints clarify a measurement disagreement, and when do they hide uncertainty or leave competing explanations unresolved?

Use controlled faults, held-out operating regimes, correlated calibration and real-record replay to test that question. Retain failures and ambiguities; distinguish detection, isolation, uncertainty calibration and model adequacy. A reduced system must preserve external flows, timing, correlations and boundary assumptions needed by the balance.

Measure accepted diagnostic usefulness alongside total review effort, runtime and data movement. Python/Julia/Rust/C++ and CUDA comparisons need separately implemented providers, matched numerical contracts and identified hardware. [Shared research protocol](https://github.com/giasonpooni/Notations-Systems-Terminal/blob/b41b84922d4963a9206202029afd1e78b9451f9c/RESEARCH_PROGRAMME.md).

## Tests and further reading

```sh
uv run --frozen --python 3.13 --dev pytest -q -o addopts= -m "not slow and not extended"
uv run --frozen --python 3.13 --dev pytest -q
```

[Usage](docs/USAGE.md) · [Methods](docs/METHODS.md) · [Capabilities](docs/CAPABILITIES.md) · [Contributing](docs/CONTRIBUTING.md) · [Research history](docs/RESULTS.md) · [Data provenance](data/daf/PROVENANCE.md)

The complete previous README is preserved byte-for-byte as [DEVELOPMENT_REFERENCE.md](DEVELOPMENT_REFERENCE.md), using its original Git blob at the same root-relative base. No numerical code, data, tests, dependency, licence or release state changes here. No new test or GPU qualification is claimed.

## License

[MIT License](LICENSE). Existing source and third-party notices remain in force. Public-interest and private-IP positioning does not transfer ownership or establish nonprofit status.
