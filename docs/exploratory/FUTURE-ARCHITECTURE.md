# Future & Exploratory Architecture (Post-M1 Roadmap)

> **Notice:** The components listed in this document represent long-term research and hardware-hardening concepts. They are **not required** to adopt **Profile 0** or implement the active **M0/M1 Core**.

## Deferred / Exploratory Modules

* **LIMES (Proof of Human Liveness):** Cryptographic liveness attestation intended for high-assurance adversarial environments.
* **KEROS (Hardware Root of Trust):** Hardening targets involving TPM 2.0, ARM TrustZone / OP-TEE, or dedicated Secure Enclaves.
* **AGORA (Federated Governance Nodes):** Multi-node threshold governance (≥ 5 independent nodes) for decentralized protocol stewardship.
* **MNEME (Persistent Protected Audit Store):** Long-term tamper-evident storage beyond ephemeral local session logs.
* **Judicial Kill Switch:** Legal-technical emergency override mechanism requiring institutional and judicial frameworks outside M1 scope.

## Relationship to the Active Core

For current implementations and neurorights compliance without specialized hardware, refer to:
* [`STANDARD.md`](../../STANDARD.md) — **Profile 0 (Basic Neurorights Gate)**
* [`ARCHITECTURE.md`](../../ARCHITECTURE.md) — **Active Core (M0/M1)**
