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

* **Primary Research Question:** What is the degree of correlation and agreement between the locally computed envelope coherency index (`CV`) and reference electrocardiographic `RMSSD` ($\ge 250\text{ Hz}$) in healthy adults during resting baseline and controlled cognitive workload?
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
* **Reference Standard (`RMSSD`):** Beat-to-beat R–R intervals acquired via research-grade ECG or validated chest-strap sensor ($\ge 250\text{ Hz}$ sampling rate), processed per ESC/NASPE Task Force guidelines.
* **Index Metric (`CV`):** Envelope coefficient of variation (`std / mean`) computed locally via the Cortex SAL pipeline from primary **PPG** acquisition (`0.5–5.0 Hz` band-pass). *(Optional EEG recordings form a separate exploratory cohort and are never pooled with PPG.)*
* **Control Covariates:** Age, biological sex, time of day, recent caffeine/stimulant intake, subjective cognitive workload (NASA-TLX), and signal-to-noise ratio ($\text{SNR} \ge 30\text{ dB}$).

### 3.3 Experimental Procedure
1. **Calibration & Signal Quality Check (5 min):** Verify sensor contact, $\text{SNR} \ge 30\text{ dB}$, and clock synchronization.
2. **Resting Baseline (5 min):** Seated, eyes open, spontaneous breathing.
3. **Cognitive Load / Human–AI Interaction Task (10 min):** Standardized attention/working-memory or AI-assisted decision task inducing mild-to-moderate cognitive load.
4. **Recovery Period (5 min):** Post-task autonomic recovery recording.

---

## 4. Statistical Analysis and Pre-Registered Decision Rule

* **Correlation Analysis:** Pearson's $r$ (or Spearman's $\rho$ under non-normality) across session and windowed `CV`–`RMSSD` pairs.
* **Agreement Analysis:** Bland–Altman plots assessing mean bias and 95% limits of agreement after z-score/scale normalization.
* **State Classification Concordance:** Primary evaluation on the `FULL` $\leftrightarrow$ `LIMITED` transition (sensitivity, specificity, and weighted Cohen's $\kappa$). Evaluation of the `NONE` tier is **exploratory** due to expected class imbalance in a healthy adult sample.
* **Pre-Registered Decision Criterion:** If correlation falls below $r = 0.60$ or Bland–Altman limits show clinically unacceptable dispersion, the `CV` proxy is formally deprecated in `CLINICAL-BRIDGE.md`, and compliant implementations are required to compute `RMSSD` directly from certified $\ge 250\text{ Hz}$ cardiac sensors.

---

## 5. Ethics and Data Governance

* Full written informed consent and prior review by an institutional ethics committee or academic Governance Node.
* Strict adherence to Cortex Protocol data minimization: raw physiological recordings remain encrypted locally during processing and are de-identified prior to statistical aggregation.

---

## Operationalized M1 Protocol Parameters (Pre-Recruitment Freeze)

> **Scope Note:** This section freezes the operational parameters required prior to participant recruitment and IRB/CEI submission, resolving synchronization, artifact-handling, modality, power, and repeated-measures analysis requirements.

### 1. Primary Signal Modality & Filtering (`CV` Index vs. `RMSSD`)
* **Primary modality (M1):** **PPG** (photoplethysmography) is designated as the **primary** signal modality for evaluating the Hilbert-envelope `CV` index against reference ECG `RMSSD`.
* **Band-pass filter (PPG):** `0.5–5.0 Hz` zero-phase Butterworth (removing baseline wander and high-frequency EMG/motion noise).
* **EEG exclusion from primary `r`:** Consumer dry-EEG channels are **excluded** from the primary `CV`–`RMSSD` correlation pool and, if recorded, must be analyzed strictly as a **separate exploratory sub-cohort** due to distinct physiological origin and EMG contamination.

### 2. Windowing, Overlap & State Hysteresis
* **Primary analysis windows:** **60-second non-overlapping epochs** across the cognitive task and recovery segments.
* **Resting baseline reference:** **5-minute resting block** (consistent with Task Force ESC/NASPE 1996 standards for HRV validation).
* **Hysteresis (`FULL ↔ LIMITED`):** Minimum dwell time of **2 consecutive windows** (or equivalent smoothing window) before transitioning states to prevent boundary flapping.

### 3. Dual-Sensor Synchronization & Drift Limit
* **Synchronization method:** **Lab Streaming Layer (LSL)** common timestamp stream, or a mandatory **dual physical event marker** (shared start and end markers) recorded simultaneously on both reference ECG and index PPG sensors.
* **Maximum tolerated drift:** **≤ 100 ms** cumulative clock drift across the 25-minute session.
* **Exclusion/resync rule:** Sessions exceeding `100 ms` drift without verified linear drift correction are **excluded** from the primary analysis (logged transparently as instrumental loss, never counted as `CV` invalidation).

### 4. Signal Quality (`SNR`), R-Peak Interpolation, Artifacts & Respiration
* **Reference ECG sampling & interpolation:** At `≥ 250 Hz` (`4 ms` sample period), **cubic or parabolic interpolation** is applied around detected R-peaks to reduce quantization error in `R–R` intervals prior to `RMSSD` computation.
* **Operational `SNR ≥ 30 dB`:** Computed in-band (`0.5–40 Hz` for reference ECG; `0.5–5.0 Hz` for index PPG) as $10 \log_{10}(P_{\text{signal}} / P_{\text{noise}})$ over each epoch. Sensitivity analyses will explicitly report whether excluded low-SNR epochs cluster disproportionately during peak cognitive load.
* **Artifact & ectopic beat threshold:** Automated R–R artifact detection with cubic-spline interpolation; any epoch requiring **> 5 % corrected beats** is excluded from primary analysis.
* **Respiratory monitoring:** M1 records **spontaneous breathing** (with observational respiratory rate logging where available) to control for respiratory sinus arrhythmia (RSA) confounding. *(Note: `CLINICAL-BRIDGE.md` Module 1's `5.5 breaths/min` figure refers to an optional paced-breathing exercise, not the M1 concurrent-validity baseline.)*

### 5. Standardized Cognitive Task, NASA-TLX & Pre-Session Controls
* **Single standardized task (10 min):** Computerized **N-back** task using **counterbalanced block order across participants** assigned by participant ID (`ABBA`: 2–3–3–2 vs. `BAAB`: 3–2–2–3), with a fixed brief instruction/rest pause between blocks to separate difficulty from fatigue.
* **NASA-TLX timing:** Administered immediately **within 2 minutes** following task completion.
* **Pre-session controls:** Logged self-report of **caffeine/stimulant intake** (requested abstinence ≥ 4 h), **sleep duration/quality** in the preceding 24 h, and **prior nicotine/vigorous exercise** (≥ 2 h).

### 6. A Priori Power, Repeated-Measures Statistics & Bland–Altman Margins
* **A priori sample size justification:** Targeting `α = 0.05` (two-sided), `1 − β = 0.80`, null hypothesis $r_0 = 0.30$ vs. alternative $r_1 = 0.60$, requiring **≥ 30 participants** (pilot feasibility) and **≥ 57 evaluable participants** (confirmatory; Fisher $z$ calculation: $z(0.30) \approx 0.310$, $z(0.60) \approx 0.693$, $\Delta z \approx 0.384$, $n \approx 56.33 \rightarrow 57$), corresponding to **68–72 recruited** with **15–20 % over-recruitment** to absorb dropouts and low-SNR exclusions. *(Note: this power calculation applies to the Fisher $z$ correlation test; 95 % confidence intervals around Bland–Altman LoA will be reported with their empirical precision rather than treated as an independently powered test.)*
* **Repeated-measures independence:** Pooled naive Pearson/Spearman correlation and standard Bland–Altman over multiple windows from the same participant are **prohibited**. Primary inference uses **subject-level aggregated correlations** and/or **repeated-measures Bland–Altman / multilevel correlation** accounting for within-subject clustering.
* **Quantitative Bland–Altman LoA criterion (z-scored):** After z-score normalization of `CV` and `RMSSD`, **Limits of Agreement (LoA) within ±1.0 SD** represent acceptable concordance; **LoA exceeding ±1.5 SD** triggers pre-registered rejection of `CV` as exhibiting *clinically unacceptable dispersion*; values in the **grey zone (±1.0 SD < LoA ≤ ±1.5 SD)** are classified as **indeterminate / conditional** (not approved for autonomous use; requires recalibration and replication with certified cardiac reference sensors).

## References

* **Task Force of the European Society of Cardiology and the North American Society of Pacing and Electrophysiology (1996).** *Heart rate variability: Standards of measurement, physiological interpretation, and clinical use.* Circulation, 93(5), 1043–1065.
* **Shaffer, F., & Ginsberg, J. P. (2017).** *An overview of heart rate variability metrics and norms.* Frontiers in Public Health, 5, 258.
* **UNESCO (2025).** *Recommendation on the Ethics of Neurotechnology.* 43rd General Conference, November 2025.
* **Hart, S. G., & Staveland, L. E. (1988).** *Development of NASA-TLX (Task Load Index): Results of empirical and theoretical research.* Advances in Psychology, 52.
* **Kirchner, W. K. (1958).** *Age differences in short-term retention of rapidly changing information.* Journal of Experimental Psychology, 55(4).
* **Swartz Center for Computational Neuroscience (SCCN), UC San Diego.** *Lab Streaming Layer (LSL) — Documentation and time-synchronization specification.*

*(Verify exact page ranges and DOIs for Hart & Staveland, Kirchner, and LSL prior to formal CEI or journal submission.)*
