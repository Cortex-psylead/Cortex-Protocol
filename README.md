# Cortex Protocol

**Reference Architecture and RFC Specification for Local Neurophysiological Data Governance in Human–AI Interaction**

[![Status: RFC Draft](https://img.shields.io/badge/Status-RFC_v0.3.0_Draft-blue.svg)](STANDARD.md)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-green.svg)](LICENSE)
[![Tests: 53 Passing](https://img.shields.io/badge/Tests-53_Passing-brightgreen.svg)](tests/test_cognitive_shield.py)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25031284.svg)](https://doi.org/10.5281/zenodo.25031284)

## Overview

**Think of Cortex Protocol as the HTTPS padlock for your biology.**

Nobody needs to understand TLS cryptography to recognize the padlock in a browser. In the same way, **Cortex Protocol** (`CORE-STANDARD-001`) is the **single, local, revocable gate** between human biological data (heart rate variability, attention, fatigue, emotion, EEG) and external apps or AI systems.

It keeps the complexity under the hood and reduces access to one human decision: *which app wants to know something about my state, for what purpose, and for how long.*

* **Closed by default:** No body data or guesses about your state leave your device unless you explicitly open a temporary permission.
* **Minimum answers, not raw biometrics:** Apps receive the minimum necessary response—never your raw signal stream.
* **Human-facing simplicity:** Three everyday states (*Closed*, *Just-in-time*, *Protective pause*) replace cryptographic jargon.
* **Built for neurorights adoption:** Grounded in clinical psychology and neuropsychology, designed to be cited by universities, ethics committees, regulators, and privacy-first AI apps—even without specialized hardware (**Profile 0**).

### Where to Start (By Role)
* **Psychology, law, ethics, or non-technical reader:** Read **Overview** → [`docs/ALIGNMENT.md`](docs/ALIGNMENT.md) → [`docs/INSTITUTIONAL-KIT.md`](docs/INSTITUTIONAL-KIT.md).
* **Developer or app integrator:** Jump to **Quick Start** and [`STANDARD.md`](STANDARD.md).
* **Research lab planning hardware validation (`M1`):** See [`docs/RESEARCH-PROPOSAL-M1.md`](docs/RESEARCH-PROPOSAL-M1.md) and [`CLINICAL-BRIDGE.md`](CLINICAL-BRIDGE.md).

### The Ecosystem

* **Institutional Adoption Kit:** [`docs/INSTITUTIONAL-KIT.md`](docs/INSTITUTIONAL-KIT.md) — Self-service MoU template, IRB/CEI checklist, and Profile 0 adoption registry.

* **Normative & Standards Alignment:** [`docs/ALIGNMENT.md`](docs/ALIGNMENT.md) — Crosswalk mapping UNESCO (2021 & 2025), neural-data laws, and complementary IEEE standards.
* **Cortex Protocol (`main`):** Active M0/M1 technical specification and **Profile 0** baseline for neurorights alignment.
* **[OpenCare-Consent](https://github.com/Cortex-psylead/OpenCare-Consent) (`OCC-SPEC-001`):** Practical, modular, revocable informed consent templates and schemas.
* **[Cognitive-Sovereignty-Charter](https://github.com/Cortex-psylead/Cognitive-Sovereignty-Charter) (`CPL-DOC-001`):** Foundational ethical and legal principles on cognitive neutrality and sovereignty.

### Scope Split: Active Core vs. Long-Term Vision
* **Active Core (Adoptable Today):** Local permission gate (SAL Phase A/B under the hood), safety-boundary rules (Clinical Bridge), simplified dynamic consent (ETHOS), and Profile 0 baseline.
* **Long-Term / Exploratory Vision:** Full Pentagon modules (`LIMES`, `KEROS`, `AGORA`, `MNEME`, and `Judicial Kill Switch`) live in [`docs/exploratory/FUTURE-ARCHITECTURE.md`](docs/exploratory/FUTURE-ARCHITECTURE.md). They are **not required** to adopt or implement Cortex Protocol today.

> **Project Scope & Current Status:** This repository contains a functional reference implementation (`Milestone 0`) validated with synthetic signals and unit tests. Real-hardware biometric validation (`Milestone 1`) is currently specified as an open research protocol and has not yet been empirically executed.

---

## Core Architectural Components *(For Developers & Implementers)*

> **Non-technical reader?** You can skip this section and go straight to [`docs/INSTITUTIONAL-KIT.md`](docs/INSTITUTIONAL-KIT.md) or [`docs/ALIGNMENT.md`](docs/ALIGNMENT.md). The terms below explain how the gate works under the hood.

### 1. Sovereignty Abstraction Layer (SAL)
Enforces strict local boundary control so raw neurophysiological frames never leave the user's device or reach the AI model:
* **Two-Phase Tensor Transformation:**
  * **Phase A (Clinical Feature Extraction):** Extracts five normalized statistical descriptors from the signal envelope for local safety validation.
  * **Phase B (Cryptographic Obfuscation):** Applies an irreversible `HMAC-SHA256` transformation using an ephemeral session salt (>= 256 bits). Downstream AI agents receive only Phase B tensors.
* **Deterministic Memory Zeroization:** Uses explicit context-manager patterns (`__enter__` / `__exit__`) rather than garbage collection to overwrite raw frames and destroy session salts upon session termination.

### 2. Clinical Bridge & Clinical Drift Index (CDI)
Separates clinical safety rules from application or AI optimization logic:
* **Threshold Governance:** Safety thresholds are defined in a dedicated clinical specification (`CLINICAL-BRIDGE.md`) and cannot be dynamically overridden by the AI agent.
* **Dual-Threshold Drift Monitoring (CDI):** Evaluates temporal stability across sliding windows (>= 60 s) combining absolute physiological limits (*hard violations*) and deviations from an individual's rolling baseline (*soft violations*).
* **Deterministic Interruption:** Transitions through a signed finite state machine (`SAFE -> WARNING -> BLOCKED`), halting AI interaction when sustained dysregulation or signal degradation is detected.
* **Voluntary Activation Mode (VAM):** Allows users to explicitly declare high-focus or high-workload sessions with time-bounded threshold adjustments and full local audit logging.

### 3. State-Aware Dynamic Consent (`ETHOS`)
Models informed consent as a dynamic property conditioned by current physiological regulation state rather than a static one-time checkbox:
* **FULL:** Nominal autonomic stability; standard consent flows permitted.
* **LIMITED:** Elevated sympathetic arousal / early drift warning; requires explicit double confirmation.
* **NONE:** Sustained dysregulation or active CDI block; new consent requests are blocked and active telemetry permissions are automatically revoked.

---

## Quick Start

### Standard Python Environment
```bash
git clone https://github.com/Cortex-psylead/Cortex-Protocol.git
cd Cortex-Protocol
pip install -r requirements.txt
python src/sal/cognitive_shield.py
```
Running the demo generates `cortex_demo.png`, illustrating baseline initialization, synthetic frame processing, and a deterministic CDI block event.

### Running the Test Suite
```bash
python tests/test_cognitive_shield.py
pytest tests/test_profile0_gate.py -v
```
Expected result: `23 tests, 23 passed` (covering sensor handshake validation, two-phase transformation, CDI state transitions, dynamic consent revocation, and session destruction).

### Android / ARM64 (Termux)
```bash
pkg install python-numpy python-scipy matplotlib -y
python src/sal/cognitive_shield.py
```

---

## Open Research Question (Milestone 1)

The primary unvalidated hypothesis in this specification is whether a locally computed signal-envelope coherency metric (`CV = std / mean`) can serve as a reliable real-time proxy for cardiac vagal tone (`RMSSD`) on consumer-grade hardware.

* **Proposed Validation Design:** Simultaneous acquisition comparing Hilbert-envelope `CV` against gold-standard ECG / chest-strap `RMSSD` (>= 250 Hz) using Pearson/Spearman correlation and Bland–Altman agreement analysis (detailed in [CLINICAL-BRIDGE.md](CLINICAL-BRIDGE.md), Module 3).
* **Fallback Rule:** If empirical correlation fails to meet pre-registered criteria (`r < 0.60`), the `CV` approximation is deprecated in favor of direct `RMSSD` computation from certified cardiac sensors.

---

## Repository Structure

| Path | Description |
| :--- | :--- |
| `docs/ALIGNMENT.md` | Normative & standards alignment crosswalk (UNESCO, neural-data laws, IEEE) |
| `docs/INSTITUTIONAL-KIT.md` | Self-service MoU template, IRB/CEI checklist & adoption registry |
| `examples/profile0_gate_demo.py` | Minimal zero-dependency **Profile 0** executable gate demo |
| `tests/test_profile0_gate.py` | Automated `pytest` suite verifying Profile 0 invariants |
| `STANDARD.md` | Normative RFC specification (`SHALL` / `SHOULD` / `MAY` requirements) |
| `CLINICAL-BRIDGE.md` | Psychophysiological rationale, safety margins, and Milestone 1 validation design |
| `ARCHITECTURE.md` | Local data boundaries, session isolation, and state machine topology |
| `SECURITY.md` | Threat model, cryptographic assumptions, and audit findings |
| `docs/RESEARCH-PROPOSAL-M1.md` | Milestone 1 empirical validation protocol (`CV` vs. `RMSSD`) |
| `docs/exploratory/` | Long-term conceptual notes and vision drafts |
| `src/sal/` | Reference implementations (`cognitive_shield.py`, `cognitive_shield_v2.py`) |
| `tests/` | Unit and integration test suite (`test_cognitive_shield.py`) |

---

## Companion Specification: OpenCare-Consent

- **[OpenCare-Consent (`OCC-SPEC-001`)](https://github.com/Cortex-psylead/OpenCare-Consent):** A standalone, discipline-agnostic open standard for clinical tool transparency and modular, revocable informed consent (available in printable paper sheets and JSON schemas). It complements `Cortex-Protocol` by translating autonomy, unbundled permissions, and prudence under cognitive/emotional load into practical clinical workflows.

## Author & Context

Developed by **Jhon Andry Marín Bravo** (Psychologist, Diploma in Neuropsychology) as an exploratory architecture bridging clinical neuropsychology, human factors, and privacy-by-design AI governance.


## Citation

If you reference this specification or software architecture in academic or technical work, please cite:

> Marin Bravo, J. A. (2026). *Cortex Protocol: Reference Architecture and RFC Specification for Local Neurophysiological Data Governance in Human–AI Interaction* (v0.3.0-rfc). Zenodo. https://doi.org/10.5281/zenodo.25031284

## License

Released under the **GNU General Public License v3.0** ([LICENSE](LICENSE)).
