# Milestone 1 Research Protocol: Concurrent Validity of Local Signal-Envelope Coherency (`CV`) Against Cardiac Vagal Tone (`RMSSD`)

**Protocol Reference:** `Cortex-Protocol` (`CORE-STANDARD-001` / `CLINICAL-BRIDGE.md` Module 3)  
**Principal Author:** Jhon Andry Marin Bravo (Psychologist, Diploma in Neuropsychology)  
**Status:** Open for Institutional Collaboration & Ethics Review (IRB / Governance Node)

---

## 1. Background and Rationale

As AI agents increasingly mediate cognitive work, education, and behavioral support, users face risks of cognitive overload, autonomic dysregulation, and compromised decision-making capacity. The **Cortex Protocol** defines an on-device **Sovereignty Abstraction Layer (SAL)** and a **Clinical Drift Index (CDI)** that computes a local signal-envelope coherency index (`CV = std / mean` via Hilbert transform) to regulate AI interaction and dynamic informed consent (`ETHOS`).

However, using a locally computed envelope `CV` from consumer-grade sensors as a real-time proxy for cardiac vagal tone (`RMSSD`) remains an empirically unvalidated hypothesis. Establishing its concurrent validity—or falsifying it—is required before deploying `CV`-based thresholds in clinical or educational settings.

---

**Neurorights Relevance:** Empirically validating which physiological signals genuinely reflect autonomic state—and which fail or produce false positives—protects fundamental neurorights in practice. It establishes an evidentiary boundary that prevents commercial platforms from justifying invasive biometric surveillance or behavioral manipulation using unvalidated proxies.

## 2. Research Question and Objectives

* **Primary Research Question:** What is the degree of correlation and agreement between the locally computed envelope coherency index (`CV`) and reference electrocardiographic `RMSSD` ($\ge 250	ext{ Hz}$) in healthy adults during resting baseline and controlled cognitive workload?
* **Primary Objective:** Determine the concurrent validity and measurement agreement of `CV` relative to gold-standard `RMSSD` as an operational indicator of autonomic regulation.
* **Specific Objectives:**
  1. Compute time-aligned `CV` (Cortex SAL pipeline) and R–R interval `RMSSD` across standardized resting and cognitive-load windows.
  2. Quantify linear/rank correlation and Bland–Altman bias and 95% limits of agreement between `CV` and `RMSSD`.
  3. Evaluate primary classification concordance for the `FULL` $\leftrightarrow$ `LIMITED` transition (sensitivity, specificity, weighted Cohen's $\kappa$) when mapping `CV` vs. `RMSSD`. Because genuine `NONE` states (extreme dysregulation) are expected to be rare in healthy adults during a 10-minute cognitive task, `NONE`-tier metrics will be reported strictly as **exploratory/descriptive** if sufficient prevalence is observed.
  4. Apply a pre-registered decision rule to retain `CV` or deprecate it in favor of direct `RMSSD` acquisition.

---

## 3. Methodology

### 3.1 Study Design and Sample
* **Design:** Observational, cross-sectional concurrent validation study with synchronized dual-stream recording.
* **Target Sample:** Healthy adult volunteers ($n \ge 30$ initial pilot; $n \ge 50$ confirmatory cohort subject to formal *a priori* power calculation and institutional ethics approval).
* **Exclusion Criteria:** Diagnosed arrhythmias, pacemaker dependency, or acute cardiovascular medication affecting beat-to-beat variability.

### 3.2 Instruments and Variables
* **Reference Standard (`RMSSD`):** Beat-to-beat R–R intervals acquired via research-grade ECG or validated chest-strap sensor ($\ge 250	ext{ Hz}$ sampling rate), processed per ESC/NASPE Task Force guidelines.
* **Index Metric (`CV`):** Envelope coefficient of variation (`std / mean`) computed locally via the Cortex SAL pipeline from parallel PPG/EEG acquisition.
* **Control Covariates:** Age, biological sex, time of day, recent caffeine/stimulant intake, subjective cognitive workload (NASA-TLX), and signal-to-noise ratio ($	ext{SNR} \ge 30	ext{ dB}$).

### 3.3 Experimental Procedure
1. **Calibration & Signal Quality Check (5 min):** Verify sensor contact, $	ext{SNR} \ge 30	ext{ dB}$, and clock synchronization.
2. **Resting Baseline (5 min):** Seated, eyes open, spontaneous breathing.
3. **Cognitive Load / Human–AI Interaction Task (10 min):** Standardized attention/working-memory or AI-assisted decision task inducing mild-to-moderate cognitive load.
4. **Recovery Period (5 min):** Post-task autonomic recovery recording.

---

## 4. Statistical Analysis and Pre-Registered Decision Rule

* **Correlation Analysis:** Pearson's $r$ (or Spearman's $
ho$ under non-normality) across session and windowed `CV`–`RMSSD` pairs.
* **Agreement Analysis:** Bland–Altman plots assessing mean bias and 95% limits of agreement after z-score/scale normalization.
* **State Classification Concordance:** Primary evaluation on the `FULL` $\leftrightarrow$ `LIMITED` transition (sensitivity, specificity, and weighted Cohen's $\kappa$). Evaluation of the `NONE` tier is **exploratory** due to expected class imbalance in a healthy adult sample.
* **Pre-Registered Decision Criterion:** If correlation falls below $r = 0.60$ or Bland–Altman limits show clinically unacceptable dispersion, the `CV` proxy is formally deprecated in `CLINICAL-BRIDGE.md`, and compliant implementations are required to compute `RMSSD` directly from certified $\ge 250	ext{ Hz}$ cardiac sensors.

---

## 5. Ethics and Data Governance

* Full written informed consent and prior review by an institutional ethics committee or academic Governance Node.
* Strict adherence to Cortex Protocol data minimization: raw physiological recordings remain encrypted locally during processing and are de-identified prior to statistical aggregation.
