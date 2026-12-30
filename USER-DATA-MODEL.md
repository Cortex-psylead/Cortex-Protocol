# 📊 User Data Model: Sovereign Mathematical Tensors

### The Standard for Ephemeral and Private Physiological Information
This document defines how the **Cortex Protocol** structures and protects user data. In plain terms, raw body signals are never stored or shared—only **anonymous summaries of your state** (called *sovereign tensors* in the technical sections below).

---

## 🧭 Design Philosophy: Data as a Biological Extension

User data in the Cortex Protocol follows three absolute principles:
1. **Ephemeral by Default:** Raw biometric signals (HRV, EEG, Voice) exist only in volatile memory (RAM) and are destroyed immediately after being processed into mathematical tensors.
2. **Sovereign Encryption:** Any data that persists (user preferences, local learning weights) is encrypted using hardware-backed keys (e.g., Secure Enclave — post-M1 `KEROS` hardening target) that the Protocol cannot access without a direct user command.
3. **Information over Data:** We store the *meaning* (e.g., "State: Flow") rather than the *measurement* (e.g., "Heart Rate: 85bpm").

---
## 🚦 Human-Facing Contract: Three Everyday States

Before exposing technical layers (`Transient`, `Tensor`, `Insight`) or BIDS-Physio details to implementers, every Cortex-compliant interface presents the user with three plain-language states:

1. **Closed (Default):** No body data or guesses about your state leave your device (*zero biological telemetry egress*).
2. **Temporary Session Access (*Just-in-Time*):** Single-purpose permission tied only to the current session or task via [`OpenCare-Consent`](https://github.com/Cortex-psylead/OpenCare-Consent), **revocable in one tap**.
3. **Protective Pause:** When signs of fatigue, rush, or elevated tension are noticed, the gate adds a gentle check before sensitive actions (new permissions, long terms, impulsive confirmations) without locking or punishing the user. *(Distinct from hard `ETHOS` `NONE` / `BLOCKED` suspension in **Level 1**, which immediately revokes active consent on critical safety violations.)*

**Human-Centered UX Contract *(heuristic defaults pending empirical testing with non-technical users)*:**
* **Local-only micro-copy & guilt-free exit (`Protective Pause`):** Prompt must stay neutral and non-diagnostic—e.g., *"It looks like you may be tired or rushed right now. Do you want to grant this permission anyway?"*—with two symmetric actions (**"Better later"** / **"Continue anyway (once)"**) plus an optional **"Pause reminders for 30 min"** for benign false positives (stairs, coffee, urgent deadlines). External apps **never** see this state; they receive only the same opaque unavailable response as **Closed**.
* **Effort-parity rule (anti-dark-pattern):** Revoking or returning to **Closed** must always be as visible and take **the same or fewer taps** than granting **Temporary Session Access**, with no guilt-tripping confirmation dialogs.

## 📐 Data Layers
The protocol organizes information into three distinct, isolated layers:
### 1. The Transient Layer (Raw Signals)
- **Status:** **NON-PERSISTENT.**
- **Content:** Raw buffers from microphones, heart rate sensors, and environmental sensors.
- **Handling:** These stay within the **Sovereignty Abstraction Layer (SAL)**. They are piped directly into the Mathematical Privacy Layer and then wiped from memory.
### 2. The Tensor Layer (Anonymized Features)
- **Status:** **EPHEMERAL / ENCRYPTED.**
- **Content:** Vectorized mathematical representations of the user's state. 
- **Purpose:** Used by the **Acolyte** to understand intent and cognitive load without knowing the raw biological values.
- **Privacy (M0 vs. Roadmap):** In the current **Milestone 0 (M0)** implementation, Phase B obfuscation uses **HMAC-SHA256 with an ephemeral session salt** (cryptographic obfuscation and integrity binding—not formal differential privacy). **Differential Privacy** with a calibrated privacy budget ($\varepsilon$) is planned exclusively for future population-level aggregation and federated training (*post-M1 roadmap*).
### 3. The Insight Layer (Sovereign History)
- **Status:** **OPT-IN / PERSISTENT.**
- **Content:** Derived personal trends (e.g., "Weekly Focus Trend", "Your Usual Calm Rhythm" — *Ventral Vagal Baseline* in technical docs).
- **Storage:** Stored locally in an encrypted vault.
- **Interoperability:** Uses a simplified version of the **BIDS-Physio** standard (labeled for users as **"Standard export for your health professional"**) so history can be shared for clinical review without exposing direct identity.

---
## 🔐 The "No-Trace" Guarantee

> **In plain English:** External apps do **not** save your pulse or raw signals. Your personal trend history exists **only** on your device if you explicitly turn on local saving.

| Data Type | Storage Location | Retention | Access Level |
| :--- | :--- | :--- | :--- |
| **Raw Voice** | RAM only | Milliseconds | SAL only |
| **Raw HRV** | RAM only | Milliseconds | SAL only |
| **State Tensors** | Secure Sandbox | Session only | Acolyte |
| **Clinical Trends** | Encrypted Vault | User-defined | User Only |

---
## 🛠️ Implementation for Contributors
### 🔢 Tensor Conversion (Roadmap: The OpenMined Path — Post-M1)
All modules must emit data in **Encapsulated Tensor** format (plain-language equivalent: *"anonymous summary of your state, without raw signals"*). A module cannot send a raw integer representing "Heart Rate". It must send a normalized, obfuscated vector (`HMAC-SHA256` with ephemeral session salt in M0; formal Differential Privacy is a post-M1 roadmap target) that the Acolyte's neural engine can interpret.
### 🔑 Key Management
The protocol utilizes the device's **Root of Trust**:
- **Android:** Keystore + OP-TEE *(post-M1 `KEROS` hardening target)*.
- **Linux/Desktop:** TPM 2.0 / LUKS *(post-M1 `KEROS` hardening target)*.
- **Keys:** Generated locally, never backed up to the cloud, and destroyed if the user invokes the "Protocol Wipe" command.

---
## 📊 Research Interoperability
To support the **Clinical Bridge**, the protocol allows for "Sovereign Research Contributions":
- Users can choose to share **Mathematical Gradients** (not data) with **Governance Nodes** (Universities).
- This uses **Federated Learning**, allowing the protocol to become smarter for everyone while the user's individual data remains on their own silicon.

---
> *"In the Cortex Protocol, your data is not an asset to be harvested. It is a biological signature that belongs only to you. We don't store your life; we help you navigate it."*
