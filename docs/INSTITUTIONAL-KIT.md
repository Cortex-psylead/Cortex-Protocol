# Institutional Adoption Kit (Self-Service)

> **Purpose:** Turnkey templates enabling any university, research lab, ethics committee (IRB/CEI), or independent team worldwide to adopt **Cortex Protocol (`v0.3.0-rfc`)** or launch a **Milestone 1** pilot without waiting for central coordination.
> **Disclaimer:** These templates are starting drafts (non-binding except for confidentiality, data custody, and non-exclusivity clauses once executed)—not formal legal advice. Adapt to local jurisdiction and institutional legal counsel prior to execution. **Never commit personal ID numbers or signed agreements containing personal data to public repositories.**

## 1. Non-Binding Academic Collaboration / MoU Template (1 Page)

**Parties:** `[Institution / Faculty / Lab Name]` ("Collaborator") and `[Named Legal Entity OR Named Principal Maintainer / Natural Person, Affiliation — complete official ID/registration strictly in the privately executed copy]` ("Steward Contact").

**Governing Law & Non-Binding Scope:** Interpreted under `[Applicable Jurisdiction / Law]`. This document is a **non-binding academic letter of intent**, *except* for Section 2 (non-commercial neutrality / non-exclusivity), Section 3 (confidentiality & open-science publication terms), and Section 4 (exclusive local data custody & security responsibility), which apply upon signature.

1. **Purpose:** Establish non-exclusive academic collaboration to evaluate **Profile 0** neurorights controls and/or execute the concurrent-validity protocol in `docs/RESEARCH-PROPOSAL-M1.md`.
2. **Non-Commercial & Anti-Capture Neutrality:** This collaboration involves no equity, vendor lock-in, exclusivity, or undisclosed commercial funding from neurotechnology, AI, or hardware vendors.
3. **Intellectual Property & Open Science (Re-identification Guard):** Protocol specifications remain under their open licenses (`GPL-3.0` for code/spec). Peer-reviewed publications and negative results (including `r < 0.60` findings) belong to the publishing researchers. **Public open-science deposits (e.g., Zenodo/GitHub) default strictly to aggregated summary statistics.** Sharing individual-level de-identified microdata from small cohorts (e.g., `n < 100`, covering M1 `n = 30–72`) is prohibited unless separately authorized in informed consent *and* processed under a documented anonymization/generalization protocol covering quasi-identifiers (e.g., age, sex, session time, caffeine intake). Neither party discloses non-public participant or internal review records without authorization.
4. **Operational Independence, Data Custody & Incident Responsibility:** The Collaborator acts as the **sole local data controller** for all human-subject recordings and assumes **exclusive responsibility** for encryption, access control, incident/breach response (e.g., lost, stolen, or compromised devices holding raw ECG/PPG/EEG), notification to affected participants and competent supervisory authorities within statutory deadlines verified locally (e.g., applicable SIC reporting regime in Colombia under Law 1581/2012 and Decree 1074/2015), retention timelines, and **verifiable destruction** (secure deletion with written completion record) upon pilot close or IRB/CEI deadline. **No raw biometric data is ever transmitted to the Steward Contact or Cortex Protocol maintainers, who assume zero custodial or breach-notification liability.**
5. **No Clinical Liability:** Cortex Protocol is a non-diagnostic reference specification. It does not replace medical judgment, clinical diagnosis, or statutory ethics review.
6. **Term & Termination:** Effective for **12 months**, renewable by mutual notice, and terminable by either party at any time with written notice and zero penalty.

## 2. IRB / Ethics Committee (CEI) Fast-Track Checklist

Use this 12-point check to screen a **Profile 0** deployment or **M1** validation pilot:

- [ ] **Non-diagnostic framing:** Explicitly states the tool/study does *not* diagnose mental or medical conditions.
- [ ] **Minimal risk & non-vulnerability (IRB/CEI authority):** Uses only non-invasive sensors (if any) in healthy voluntary adults (analogous to Resolution 8430/1993 Art. 11(b)). *Final risk classification and confirmation of non-vulnerable populations rest exclusively with the local IRB/CEI.*
- [ ] **Closed by default:** No raw physiological signal leaves the local device unless explicitly scoped.
- [ ] **Modular, revocable consent:** Participants can grant, decline, or revoke biometric/data permissions in one action (`OpenCare-Consent`, `OCC-SPEC-001`) without penalty.
- [ ] **Sensitive data & explicit optionality (*carácter facultativo*):** Informed consent explicitly states that biometric/physiological data are *sensitive* and that participants are **not obligated** to authorize their processing (e.g., Colombia Law 1581/2012 Arts. 5, 6, 9; verify current compiled rules in Decree 1074/2015).
- [ ] **Controller contact & free data-subject rights:** Informed consent displays contact details of the local Data Controller (*Responsable del Tratamiento*) and a **free mechanism** to exercise access, update/rectification, revocation, and erasure rights (e.g., Law 1581/2012 Art. 8).
- [ ] **Academic subordination safeguard:** If recruiting students from the same faculty/department, recruitment and consent are collected by an independent third party (not the grading instructor), with zero academic penalty or grading impact for declining or withdrawing.
- [ ] **De-identification, retention & verifiable destruction:** Raw recordings are encrypted locally, separated from direct identifiers, assigned a fixed retention ceiling by the local IRB/CEI, and securely deleted with a completion record at close. Public open-science release defaults strictly to aggregated statistics.
- [ ] **Incidental findings protocol:** Specifies (a) **who is qualified** to flag an irregularity (designated trained personnel, never untrained students), (b) the **institutional referral route** (university health service or participant's external healthcare provider/EPS) and **maximum communication timeframe** (immediate for acute emergency), and (c) an explicit **false-reassurance warning** stating that non-diagnostic research recording may fail to detect real cardiac or medical conditions.
- [ ] **Negative-result commitment (M1):** Commits to publishing or reporting outcomes regardless of whether `CV` meets `r ≥ 0.60`.
- [ ] **Funding transparency:** Confirms absence of undisclosed funding from neurotech/AI vendors.
- [ ] **Local legal review:** Verified against applicable national data-protection and human-subjects laws (including breach-reporting obligations and current regulatory decrees).

## 3. Profile 0 Self-Adoption & Public Registry Record

Any independent app, lab, or university implementing **Profile 0** (`STANDARD.md`, Part IV) may publish a voluntary self-declaration (e.g., in its README or via a GitHub Issue labeled `[Profile-0-Adoption]`) containing:

* **Project / Institution name & URL**
* **Adoption scope:** `Profile 0` (4 invariants) / `M1 Replication` / `Pilot Node`
* **Verification link:** Public test log, code reference, or ethics-approval reference (no participant data)
* **Date & contact email / maintainer handle**
* **Known limitations:** Any partial compliance or pending items (transparency over perfection)

## 4. Simple Success Metrics (Adoption Signals)

To track real-world traction without central telemetry, the project measures adoption strictly through public, opt-in milestones:

1. **Independent M1 replications** initiated or published (target: ≥ 1).
2. **Active Pilot / Full Governance Nodes** listed in `GOVERNANCE.md` (target: ≥ 2 independent reviewers to exit single-maintainer transition).
3. **Public Profile 0 self-declarations** by apps, labs, or civic initiatives.
4. **Citations or references** in theses, ethics guidelines, or neurorights policy briefs.
