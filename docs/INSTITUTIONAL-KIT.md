# Institutional Adoption Kit (Self-Service)

> **Purpose:** Turnkey templates enabling any university, research lab, ethics committee (IRB/CEI), or independent team worldwide to adopt **Cortex Protocol (`v0.3.0-rfc`)** or launch a **Milestone 1** pilot without waiting for central coordination.
> **Disclaimer:** These templates are non-binding starting drafts—not formal legal advice. Adapt to local jurisdiction and institutional legal counsel prior to execution.

## 1. Non-Binding Academic Collaboration / MoU Template (1 Page)

**Parties:** `[Institution / Faculty / Lab Name]` ("Collaborator") and the open-source contributors of **Cortex Protocol** (non-commercial, community-governed standard).

1. **Purpose:** Establish non-exclusive academic collaboration to evaluate **Profile 0** neurorights controls and/or execute the concurrent-validity protocol in `docs/RESEARCH-PROPOSAL-M1.md`.
2. **Non-Commercial & Anti-Capture Neutrality:** This collaboration involves no equity, vendor lock-in, exclusivity, or undisclosed commercial funding from neurotechnology, AI, or hardware vendors.
3. **Intellectual Property & Open Science:** Protocol specifications remain under their open licenses (`GPL-3.0` for code/spec). Peer-reviewed publications, datasets (anonymized/aggregated), and negative results (including `r < 0.60` findings) belong to the publishing researchers and may be shared freely under open-science principles.
4. **Data Custody & Responsibility:** The Collaborator acts as the sole local data controller for any human-subject recordings, ensuring local encryption, de-identification, and compliance with applicable laws (e.g., GDPR, Colombia Law 1581/2012, or local equivalents). **No raw biometric data is ever transmitted to Cortex Protocol maintainers.**
5. **No Clinical Liability:** Cortex Protocol is a non-diagnostic reference specification. It does not replace medical judgment, clinical diagnosis, or statutory ethics review.
6. **Term & Termination:** Effective for **12 months**, renewable by mutual notice, and terminable by either party at any time with written notice and zero penalty.

## 2. IRB / Ethics Committee (CEI) Fast-Track Checklist

Use this 10-point check to screen a **Profile 0** deployment or **M1** validation pilot:

- [ ] **Non-diagnostic framing:** Explicitly states the tool/study does *not* diagnose mental or medical conditions.
- [ ] **Minimal risk classification:** Uses only non-invasive sensors (if any) in healthy/voluntary adults (e.g., analogous to Resolution 8430/1993 Art. 11(b)).
- [ ] **Closed by default:** No raw physiological signal leaves the local device unless explicitly scoped.
- [ ] **Modular, revocable consent:** Participants can grant, decline, or revoke biometric/data permissions in one action (`OpenCare-Consent`, `OCC-SPEC-001`) without penalty.
- [ ] **Sensitive data notice:** Informed consent clearly identifies biometric/physiological data as *sensitive* and voluntary.
- [ ] **De-identification & retention:** Raw recordings are encrypted locally, separated from direct identifiers, and assigned a clear deletion date.
- [ ] **Incidental findings path:** Defines a referral message to external medical care (without diagnosing) if an obvious irregularity is noticed during recording.
- [ ] **Negative-result commitment (M1):** Commits to publishing or reporting outcomes regardless of whether `CV` meets `r ≥ 0.60`.
- [ ] **Funding transparency:** Confirms absence of undisclosed funding from neurotech/AI vendors.
- [ ] **Local legal review:** Verified against applicable national data-protection and human-subjects laws.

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
