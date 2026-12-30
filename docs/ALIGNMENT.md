# Normative & Standards Alignment Crosswalk

> **Scope & Legal Disclaimer:** This document maps how **Cortex Protocol (`v0.3.0-rfc`)** translates principles from international ethics frameworks, emerging neural-data laws, and complementary technical standards into verifiable software controls *(architectural safeguards; legal sufficiency requires independent local counsel review)*. It is an architectural crosswalk for researchers, ethics boards, and policy reviewers—**not** a claim of formal legal compliance, regulatory certification, or endorsement by any body listed below.

## 1. Human-Rights, Policy & Legal Frameworks

| Framework / Entity | Key Mandate / Finding | How Cortex Protocol Operationalizes It | Active Scope |
| :--- | :--- | :--- | :--- |
| **UNESCO — Recommendation on the Ethics of Neurotechnology** *(43rd General Conference, Nov 2025)* | Recognizes neural data as uniquely sensitive; calls for prior, free, and informed consent, protection of freedom of thought, transparency, accountability, and strict safeguards against misuse. | Enforces **closed-by-default** data egress, granular revocable consent via **OpenCare-Consent (`OCC-SPEC-001`)**, zero raw biometric egress, and user-inspectable local audit logs. | **Profile 0** & **Level 1+** |
| **UNESCO — Recommendation on the Ethics of Artificial Intelligence** *(2021)* | Emphasizes human oversight, proportionality, transparency, and privacy across AI lifecycles. | Separates clinical safety authority (**White Branch**) from technical implementation; forbids cloud-based raw biometrics and engagement-maximizing thresholds (*Anti-Capture*). | **Profile 0** & **Level 1+** |
| **Neurorights Foundation** *(Consumer Neurotech Privacy Report, April 2024)* | Found that nearly every consumer neurotechnology company reviewed appeared to retain access to consumers' neural data with no meaningful limitations. | Directly addresses the gap by requiring **Profile 0** gates to deny raw biometric egress by default and expose only minimal, purpose-scoped, time-bounded states. | **Profile 0** |
| **Chile — Constitutional Neurorights Reform** | Pioneer framework establishing constitutional protection for mental privacy, personal identity, and cognitive liberty. | Provides a concrete software boundary (**Human-Facing Three-State Contract**: *Closed*, *Just-in-Time*, *Protective Pause*) aligned with the **Cognitive Sovereignty Charter (`CPL-DOC-001`)**. | **Profile 0** & **Level 1+** |
| **United States — Colorado & California Neural Data Laws** *(enacted 2024)* | First U.S. state statutes extending consumer privacy protections specifically to neural data. | Reduces compliance exposure through **local-only processing**, minimal-state responses, and ephemeral session handling (HMAC-SHA256 obfuscation in M0; formal Differential Privacy scoped post-M1). | **Profile 0** & **M0/Post-M1** |
| **Colombia — Statutory Law 1581 of 2012** *(Arts. 5, 6, 8, 9)* | Classifies biometric and health-related data as *sensitive data*; requires prior, explicit, informed, and optional authorization with rights to access and revocation. | Models explicit, optional (*carácter facultativo*), revocable authorization via **OpenCare-Consent**, local encryption, and one-action revocation in `Profile0Gate`. Local consent forms must additionally state controller contact details and free Art. 8 rights *(verify current compiled rules in Decree 1074/2015)*. | **Profile 0** & **M1** |
| **Colombia — Resolution 8430 of 1993** *(Art. 11, literal b)* | Governs health research involving human participants; defines non-invasive prospective observational studies as *minimal-risk research*. | Anchors **M1 (`docs/RESEARCH-PROPOSAL-M1.md`)** as a non-invasive, non-diagnostic concurrent-validity protocol subject to IRB/ethics review and explicit written consent. *Final risk classification and verification of non-vulnerable populations (including avoiding undue academic subordination when recruiting own students) belong exclusively to the local IRB/CEI.* | **M1 Research** |
| **European Union — GDPR** | Data minimization, purpose limitation, and explicit consent for special-category biometric/health data. | Mirrors data minimization via **Transient / Tensor / Insight** separation (`USER-DATA-MODEL.md`) and simplified **BIDS-Physio** export for authorized research. | **Profile 0** & **Level 1+** |

## 2. Complementary Technical Standards (Non-Competing)

Cortex Protocol does **not** seek to replace existing engineering or biomedical standards. It operates specifically at the **local consent gate and clinical-safety boundary** layer:

| Standard | Primary Focus | Relationship to Cortex Protocol |
| :--- | :--- | :--- |
| **IEEE P2731** | Unified terminology for Brain-Computer Interfaces (BCIs). | Complementary: standardizes BCI vocabulary; Cortex governs local permissioning and raw-data egress boundaries. |
| **IEEE P2794** | Reporting of *in vivo* neural interface research. | Complementary: supports reproducible research reporting alongside **M1** validation documentation. |
| **IEEE P2895** | Taxonomy for responsible use and privacy of human-generated data. | Complementary: provides conceptual privacy taxonomy; Cortex **Profile 0** offers a minimal executable reference gate. |
| **IEEE P2933** | TIPPSS (*Trust, Identity, Privacy, Protection, Safety, Security*) for Clinical IoT. | Complementary: targets medical-device IoT stacks; Cortex addresses consumer/local AI-to-human boundaries prior to heavy clinical certification. |

## 3. Maintenance Policy

* Entries in this crosswalk are informational mappings maintained by the project stewards and reviewed alongside major RFC releases.
* Jurisdictions and standards evolve rapidly; adopters deploying **Level 1+** systems in regulated clinical or educational settings **MUST** conduct independent local legal and ethics review (e.g., IRB/CEI).
* *Last aligned against:* `Cortex Protocol v0.3.0-rfc` (`STANDARD.md`, `WHITE_PAPER.md`, `docs/RESEARCH-PROPOSAL-M1.md`).
