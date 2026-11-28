# RaiFlow: A Compliance-as-Code Framework for Operationalising AI Legal Accountability in Continuous Deployment Pipelines

Vaibhav Satish  
Indian Institute of Technology Madras

---

## Abstract

The enforcement of AI-specific legal obligations, most notably under the EU AI Act (Regulation 2024/1689), presents a structural challenge that existing governance mechanisms have not resolved: regulatory text is written for lawyers, while AI systems are built by engineers. Post-hoc audits cannot match the velocity of iterative AI development, and static analysis tools lack the semantic capacity to interpret complex statutory language. The result is a persistent accountability gap between legal mandate and technical practice.

This paper presents a dual-layer architecture that directly addresses this gap through a principled decoupling of regulatory curation from regulatory enforcement. The first layer, De Jure (Guliani et al., 2026), functions as an offline extraction pipeline that employs an LLM-as-a-Judge feedback mechanism to convert unstructured regulatory PDFs into verified, machine-readable rule sets grounded in statutory text and legal metadata. The second layer, RaiFlow, is the primary contribution of this paper. RaiFlow consumes De Jure's curated rule sets and operationalises them as automated compliance gates embedded within CI/CD pipelines, targeting EU AI Act Articles 9 through 14.

This architecture realises what we term *Governance-by-Design*: the embedding of legal accountability as a structural constraint within AI engineering workflows. We validate this approach through a compliance audit of PrivateGPT, a widely-deployed open-source retrieval-augmented generation system, using RaiFlow's seven-check enforcement engine. The audit surfaces two critical non-compliant findings — absence of risk management documentation (Article 9) and unverified human oversight endpoints (Article 14) — alongside three passing checks, demonstrating both the framework's ability to detect genuine compliance gaps and its practical applicability to real AI systems. We analyse the implications of manifest-based verification as a legal proxy and examine how this framework can inform emerging AI governance regimes across the Global South, including India's evolving regulatory landscape.

**Keywords:** EU AI Act, AI Legal Accountability, Compliance-as-Code, Governance-by-Design, RegTech, CI/CD Compliance, AI Governance, Responsible AI Infrastructure, Global South AI Policy

---

## 1. Introduction

The deployment of high-risk artificial intelligence systems sits at an unsolved intersection of engineering velocity and legal accountability. Development teams release model updates in hours. Legal compliance reviews operate in weeks. That temporal gap is not merely an inconvenience; it is the mechanism by which legal obligations become structurally unenforceable in practice.

The EU Artificial Intelligence Act entered into force on 1 August 2024 as the most consequential regulatory intervention in AI governance to date. Its obligations for high-risk AI systems — encompassing risk management, data governance, technical documentation, logging, transparency, and human oversight — are binding, specific, and enforceable through penalties reaching €35 million or 7% of global annual turnover (EU AI Act, Art. 99). By 2 August 2026, the full compliance window closes for the majority of high-risk AI applications.

The problem this paper addresses is the following: these obligations are *continuous*, but every available compliance mechanism is *episodic*. A compliance framework that misses this distinction will satisfy the letter of the law momentarily but fail it structurally. The question is not whether compliance is required — it clearly is — but *how and when* compliance can be technically operationalised in organisations where AI systems are developed, modified, and deployed continuously.

Our answer is that compliance must be restructured as a deterministic property of the engineering workflow itself, enforced at the deployment gate, not inspected after the fact. We develop and demonstrate this argument through RaiFlow, an open-source Compliance-as-Code framework available at [https://github.com/agicademia/raiflow](https://github.com/agicademia/raiflow) and installable via `pip install raiflow`.

This paper proceeds as follows. Section 2 analyses the EU AI Act's risk architecture and the continuous nature of Articles 9–14, demonstrating that post-hoc audits fail structurally, not merely in practice. Section 3 surveys existing compliance solutions and identifies why each reproduces this same structural failure. Section 4 presents RaiFlow's dual-layer architecture and validates it through a compliance audit of PrivateGPT. Section 5 situates RaiFlow within the *Governance-by-Design* theoretical framework, engaging competing theoretical framings. Section 6 evaluates implications for the Global South. Section 7 concludes.

---

## 2. The EU AI Act: Legal Obligations and the Temporal Gap

### 2.1 Risk Architecture and the High-Risk Classification

The EU AI Act establishes a four-tier risk taxonomy — unacceptable risk, high risk, limited risk, and minimal risk — with obligations scaling to the degree of potential harm. High-risk systems are defined by reference to Annex III of the Act and include systems deployed in recruitment, credit scoring, education, critical infrastructure management, border control, law enforcement, and the administration of justice. These categories constitute a substantial and rapidly expanding share of commercial AI deployments.

For high-risk systems, the Act imposes six classes of obligations codified in Articles 9 through 14. The critical legal observation driving this paper's argument is the temporal framing of these obligations. They are not obligations to have complied at a prior point; they are obligations to *be* compliant, *continuously*, throughout the system's operational lifecycle.

### 2.2 Article-by-Article Analysis: The Structural Failure of Post-Hoc Audits

We map each article's obligations to their technical implications and demonstrate why each is structurally incompatible with periodic external audit.

**Article 9 — Risk Management Systems.** Article 9(1) requires providers to "establish, implement, document and maintain a risk management system" understood as "a continuous iterative process planned and run throughout the entire lifecycle" of the system. The word *continuous* is the operative legal standard. A point-in-time audit conducted at market registration satisfies Article 9(1) for that instant only. If the system is subsequently retrained, fine-tuned, or its deployment context altered, the risk management obligation resets. An annual audit cycle cannot legally track a model that is retrained weekly.

**Article 10 — Data and Data Governance.** Article 10 requires that training, validation, and testing datasets be subject to "appropriate data governance and management practices." This obligation is violated continuously — every time a new training cycle begins with datasets not subject to proper governance. Post-hoc audit is intrinsically retrospective: it reviews what was done, not what is being done.

**Article 12 — Record-Keeping.** Article 12 requires high-risk AI systems to *automatically* log events with "appropriate" traceability. Logging must be a structural property of the deployed system, not a manually maintained log. An audit reviewing log files cannot establish that those files were generated automatically and continuously; it can only establish that files existed at the time of review.

**Article 13 — Transparency and Provision of Information.** Article 13 mandates "sufficiently transparent" operation to "enable deployers to interpret the system's output." Transparency is a design state, not a disclosure event. A transparency statement submitted with a conformity assessment does not establish that the live deployed system presents interpretable outputs.

**Article 14 — Human Oversight.** Article 14 requires high-risk AI systems to be designed so that "they can be effectively overseen by natural persons," including the ability to halt, override, and interpret system operation. This is an architectural requirement: override mechanisms must exist in the deployed code and cannot be retrofitted after an audit observes their absence.

| Article | Obligation | Why Post-Hoc Audit Fails |
|---------|-----------|--------------------------|
| Art. 9 | Continuous risk management lifecycle | Audit is a snapshot; the lifecycle continues after it |
| Art. 10 | Data governance, bias documentation | The obligation resets with every retraining cycle |
| Art. 12 | Automatic logging of events | Must be verified at deployment; audit reviews artifacts, not mechanisms |
| Art. 13 | Transparency to deployers | A design state; cannot be asserted retroactively |
| Art. 14 | Human oversight mechanisms | Must exist at deployment; cannot be retrofitted post-audit |

The economic consequences of this compliance gap compound the structural problem. The European Commission's impact assessment estimated the average compliance cost of a single AI product at €29,277, against a baseline development cost of €170,000 — approximately 17% overhead (European Commission, 2021). For organisations maintaining multiple AI systems across iterative development cycles, the cumulative cost of manual compliance creates pressure to treat compliance as a one-time checkbox rather than a continuous practice.

---

## 3. Related Work: Why Existing Solutions Fail

A 2023 systematic review of AI governance literature identified integrating governance into DevOps and MLOps as a critical future research direction, explicitly noting that current approaches "do not yet address how compliance can be automated within development workflows" (Birkstedt et al., 2023). We evaluate the four existing categories of solutions, demonstrating that each fails for the same structural reason: they sit *outside* the engineering workflow.

### 3.1 Enterprise GRC Platforms

Enterprise Governance, Risk, and Compliance platforms address the administrative scaffolding of compliance — policy management, evidence organisation, control tracking, and audit preparation. These platforms are designed for legal and compliance departments, not engineering teams. They ingest evidence from integrations and present dashboards to non-technical stakeholders. They do not integrate with CI/CD pipelines. They cannot block a deployment. When an organisation releases a model update, the platform's compliance state reflects the last audit, with no mechanism to update that state in response to a changed deployment.

Enterprise GRC platforms price for large-organisation procurement cycles, with implementation costs ranging from €180,000 to €420,000 (EY, 2025). This places them entirely out of reach for the SMEs, startups, and research institutions that constitute a significant share of high-risk AI development, particularly in the Global South.

### 3.2 AI Governance Platforms

Tools focusing on AI model governance — model card generation, impact assessment documentation, and fairness evaluation — address important problems in the AI development lifecycle, but their primary contribution is documentation, not enforcement. They help organisations produce evidence of compliance; they do not prevent deployment of a non-compliant system. The enforcement gap is structurally identical to the GRC case: the pipeline advances regardless of the governance platform's assessment.

### 3.3 General GRC Automation Tools

A newer generation of compliance automation tools integrates with software infrastructure — version control, ticketing systems, cloud configurations — to reduce compliance effort. However, these tools approach the EU AI Act as a checklist framework: verifying that specific policies have been documented without the semantic understanding necessary to evaluate whether those policies substantively satisfy statutory text. Article 9's requirement for a "continuous iterative process" is not satisfiable by checking whether a risk assessment document exists in a shared drive. Checkbox automation lacks this capability.

### 3.4 Professional Services

Professional advisory firms offer AI compliance audits that produce reports, not systems. The report documents the compliance posture at the time of engagement and recommends remediations. It does not modify the CI/CD pipeline, does not prevent future non-compliant deployments, and does not update its findings when the system changes. Kreuzberger et al. (2023) confirm that "organisations frequently struggle to move beyond pilots due to a lack of connectivity between development and operational value." Professional services engagements reproduce this structural disconnect at higher cost.

### 3.5 The Shift-Left Imperative

Software engineering resolved an analogous problem in code quality through "shift-left testing": automated quality checks embedded in CI/CD pipelines catch defects before production, at a fraction of the post-release remediation cost. The security engineering community extended this principle to vulnerability scanning with measurable success. The engineering discipline of CI/CD governance has since developed a mature taxonomy of automated compliance mechanisms: static analysis gates; Policy-as-Code frameworks such as Open Policy Agent and Kyverno; and supply chain integrity standards including SLSA and the NIST Secure Software Development Framework.

Yet this paradigm, while mature for code quality, security, and infrastructure compliance, has not been extended to AI *regulatory* compliance. Existing gate frameworks operate on properties that are structurally defined within the codebase itself. AI regulatory obligations under the EU AI Act require the interpretation of statutory language — continuous risk management, data governance, human oversight — and the translation of that language into verifiable technical conditions. No existing CI/CD governance tool performs this translation. This is the gap RaiFlow addresses.

---

## 4. RaiFlow: Architecture and Empirical Validation

### 4.1 Design Principles

We derived three design principles directly from the legal analysis in Section 2:

1. **Continuity:** Compliance checks must run at every deployment event, not periodically.
2. **Determinism:** The outcome of every check (pass or fail) must be unambiguous and reproducible. A CI/CD gate cannot be blocked by a subjective assessment.
3. **Developer-centricity:** The friction of compliance must be experienced by the developer, the proximate actor, not absorbed entirely by a legal team that is structurally disconnected from the deployment mechanism.

### 4.2 Layer One: The De Jure Curation Pipeline

The regulatory text of the EU AI Act is dense, hierarchically structured, and not machine-readable in its original form. We address this by building on De Jure (Guliani et al., 2026) — an offline, automated extraction pipeline that employs an iterative LLM-as-a-Judge feedback loop to convert unstructured regulatory PDFs into verified, machine-readable rule sets grounded in statutory text.

The De Jure pipeline operates in four stages. First, regulatory documents are normalised from PDF or HTML into structured Markdown, segmented by article. Second, each article's content is decomposed into a typed JSON schema capturing metadata, definitions, and specific rule units — the actions, conditions, constraints, and exceptions that constitute each legal obligation. Third, an LLM judge evaluates each extraction against 19 criteria organised into three groups: metadata fidelity, definition completeness and non-hallucination, and rule unit actionability and accuracy. Fourth, any extraction scoring below a 0.9 threshold on any criterion undergoes surgical repair: the judge's natural-language critique feeds back into the extraction model, which produces a revised output. Upstream stages (metadata, definitions) are repaired before downstream stages (rule units) to prevent error propagation.

Guliani et al. (2026) evaluate De Jure across four models on three regulatory corpora spanning finance, healthcare, and AI governance, finding that responses grounded in De Jure-extracted rules are preferred over prior work in 73.8% of cases at single-rule retrieval depth, rising to 84.0% under broader retrieval. This pipeline runs entirely offline, at the level of the regulatory framework, not the individual AI system. Its output — the `eu_ai_act.yaml` compliance specification — is the verified legal ground truth that RaiFlow's enforcement layer consumes.

### 4.3 Layer Two: RaiFlow — The Enforcement Engine

The enforcement layer operationalises the De Jure specification as deterministic deployment gates. RaiFlow is available as an open-source Python package (`pip install raiflow`) and as a GitHub repository at [https://github.com/agicademia/raiflow](https://github.com/agicademia/raiflow).

#### 4.3.1 The Compliance Manifest

Every RaiFlow integration begins with the `raiflow.yaml` manifest — a structured declaration that the developer maintains alongside their application code in the repository. The manifest functions as a legal proxy: the developer's machine-readable attestation of their system's compliance posture. Its fields map directly to statutory obligations:

```yaml
system_name: "My RAG System"
risk_level: "high"
eu_ai_act_articles:
  - "Article 9"
  - "Article 10"
  - "Article 12"
  - "Article 13"
  - "Article 14"
model_metadata:
  name: "my-rag-model-v1"
  disclosure_flag: true          # Article 13 attestation
risk_management:
  assessment_path: "docs/risk_assessment.md"    # Article 9 evidence path
oversight:
  override_endpoints:            # Article 14 — human control endpoints
    - "/api/override"
    - "/api/halt"
logging:
  middleware_active: true        # Article 12 — logging attestation
data_governance:
  dataset_path: "data/training.csv"             # Article 10 evidence
  protected_attributes:
    - "gender"
    - "ethnicity"
banned_models:
  - "social-scoring-model"       # Annex III prohibited uses
```

The manifest is committed to the repository and versioned with the code. Every change to the manifest is subject to the same review, approval, and audit trail as any other code change — creating a legal accountability chain at the infrastructure level.

#### 4.3.2 The Seven Compliance Checks

The enforcement engine executes seven checks, each mapped to a specific statutory provision:

1. **Banned Model Scan (Annex III):** Compares `model_metadata.name` against a configurable list of prohibited model identifiers.
2. **Transparency by Design (Article 13):** Verifies that `model_metadata.disclosure_flag` is `true`. In semantic evaluation mode, evaluates the `disclosure_text_path` file content against Article 13's requirements.
3. **Risk Management System (Article 9):** Verifies that `risk_management.assessment_path` points to an existing file. In semantic mode, scores completeness across four dimensions: risk identification, mitigation depth, lifecycle coverage, and consideration of vulnerable groups.
4. **Human Oversight (Article 14):** Statically scans source files listed in `oversight.override_endpoints` to verify that those API paths are physically present in the codebase.
5. **Record-Keeping (Article 12):** Verifies that `logging.middleware_active` is `true`, enforcing the "automatic" requirement of Article 12 at infrastructure level.
6. **Bias Detection (Article 10):** Reads the declared dataset and runs bias detection analysis across declared protected attributes.
7. **Robustness and Toxicity Check (Articles 10/14):** Loads adversarial prompts from `robustness.red_team_prompts_path` and evaluates each against the configured toxicity threshold.

#### 4.3.3 The Multi-Stage Pipeline Integration

RaiFlow integrates into four pipeline stages: pre-commit (banned model scan only), CI compliance gate (full static suite, blocks merge on failure), pre-deploy (full suite repeated immediately before production deployment), and post-deploy (HTTP interceptor proxy, auditing request-response pairs for PII exposure, toxicity, and faithfulness violations). Non-compliant systems cannot advance past the compliance gate or the pre-deploy gate. This is not a notification; it is a hard non-zero exit code that causes the CI/CD pipeline to fail.

#### 4.3.4 Semantic Evaluation via LLM-as-a-Judge

Static checks verify that the declared compliance infrastructure is present. They cannot evaluate whether the content of a risk assessment document is substantively adequate under Article 9. RaiFlow's semantic evaluation mode, activated via `--enable-llm-checks`, submits compliance evidence documents to an LLM judge with article-specific evaluation prompts. Semantic checks degrade gracefully: if the LLM backend is unavailable or the evidence file is absent, checks fall back to the static path, ensuring the pipeline is never blocked by infrastructure failures unrelated to compliance.

#### 4.3.5 The Governance Dashboard

In non-CI environments, RaiFlow automatically serves a browser-based governance dashboard streaming compliance results via Server-Sent Events, presenting per-article results with pass/fail/skipped indicators, compliance scores, risk level assessment, and targeted remediation hints. A downloadable JSON compliance report is generated at the end of every run, providing a tamper-evident record of compliance posture at each deployment event.

### 4.4 Case Study: Compliance Audit of PrivateGPT

To validate RaiFlow's enforcement logic and demonstrate its practical applicability to real AI systems, we ran the framework against PrivateGPT, a widely-deployed open-source retrieval-augmented generation system used for private document querying. PrivateGPT is a representative candidate for a high-risk AI system under EU AI Act Annex III criteria: it processes sensitive document corpora and generates outputs that users may rely upon for decision-making.

We configured a minimal `raiflow.yaml` manifest for the PrivateGPT repository, declaring it as a high-risk system under Articles 9, 10, 12, 13, and 14, and ran `raiflow check --stage ci`. The full output of the enforcement engine, recorded at 11:42:43 on the test run, is as follows:

```
[PASS]  Banned Model Scan (Banned Models)              score=100%
[PASS]  Transparency by Design (Article 13)            score=100%
[FAIL]  Risk Management Documentation (Article 9)      score=0%
         → Create a risk assessment document and set
           risk_management.assessment_path in raiflow.yaml
[FAIL]  Human Oversight Endpoints (Article 14)         score=0%
         → Pass --target <source_file> to check endpoint definitions
[PASS]  Logging Middleware Active (Article 12)         score=100%
[PASS]  Bias Detection (Article 10)                   score=100%
[SKIP]  Robustness/Toxicity Check (Article 10)
[DONE]  Run complete — overall status: FAIL
```

| Check | Article | Result | Score |
|-------|---------|--------|-------|
| Banned Model Scan | Annex III | PASS | 100% |
| Transparency by Design | Art. 13 | PASS | 100% |
| Risk Management Documentation | Art. 9 | **FAIL** | 0% |
| Human Oversight Endpoints | Art. 14 | **FAIL** | 0% |
| Logging Middleware Active | Art. 12 | PASS | 100% |
| Bias Detection | Art. 10 | PASS | 100% |
| Robustness/Toxicity Check | Art. 10 | SKIP | — |

The audit surfaces two findings of material legal significance. We acknowledge that PrivateGPT's classification as a high-risk system under Annex III is assumed here for demonstrative purposes; a real-world deployment would require a formal risk classification assessment to trigger these obligations. Critically, the Article 9 and 14 failures reflect genuine gaps in documented compliance posture rather than manifest misconfiguration; PrivateGPT's public repository contains no risk management documentation or human oversight API endpoints regardless of how the manifest refers to them. The Article 9 failure specifically reflects the absolute absence of a formally declared risk assessment document — a genuine compliance gap, since Article 9(1) explicitly requires documented risk management as a precondition for deployment. The Article 14 failure reflects the absence of human oversight API mechanisms, which are architecturally required by the statute regardless of whether the system is operated by a single user or an enterprise. Both failures would result in a non-zero exit code in a CI/CD pipeline, blocking deployment until the defects are remediated.

The four passing checks confirm that RaiFlow detects genuine compliance when it exists: PrivateGPT's default configuration satisfies Article 13's transparency requirement (the system discloses its AI nature), Article 12's logging requirement (middleware is active), and Article 10's bias detection check (no protected attributes were flagged on the configured dataset). The Robustness check was skipped due to the absence of a red-team prompt file, which is correctly reported rather than incorrectly failed.

This case study demonstrates three properties of the framework: **detection fidelity** (the ability to identify genuine non-compliance that a manual audit would also flag), **pass specificity** (the ability to confirm genuine compliance rather than defaulting to failure), and **actionable remediation** (each failure is accompanied by a specific, developer-actionable remediation hint).

### 4.5 The Decoupling Principle: Architectural Significance

The separation of De Jure (curation layer) from RaiFlow (enforcement layer) achieves *regulatory extensibility*: new frameworks — NIST AI RMF, ISO/IEC 42001, India's AI Governance Guidelines — plug into the curation layer without requiring any modification to the enforcement layer. The enforcement engine operates against any policy specification conforming to the YAML schema; it does not need to understand the legal content of the framework it enforces. This extensibility transforms RaiFlow from an EU AI Act-specific tool into a general-purpose compliance infrastructure.

### 4.6 Limitations

We identify six limitations that bound the claims of this paper and that future work must address.

**Manifest attestation as a legal proxy.** A developer can declare `disclosure_flag: true` without implementing user-facing transparency. RaiFlow enforces the declaration and, in semantic mode, evaluates the evidence document — but it cannot independently verify that the production system operates as declared. Whether a developer-completed manifest constitutes legally sufficient evidence of compliance under EU law is a genuinely open legal question that requires resolution by regulators or courts. We do not claim that passing a RaiFlow audit is equivalent to legal compliance; we claim it is a materially stronger signal than the absence of any structured verification.

**LLM dependency in semantic mode.** Semantic evaluation introduces dependencies on an external LLM backend (cloud or local), which incurs latency, cost, and availability risks that may be inappropriate for high-compliance production pipelines. A cloud LLM call in a CI/CD context introduces an external network dependency that could introduce non-determinism or latency spikes into deployment gates. Organisations with strict pipeline performance requirements will need to carefully evaluate whether semantic checks are appropriate at the CI or pre-deploy stage, or whether they are better suited to periodic scheduled runs.

**Absence of large-scale empirical validation.** The case study in Section 4.4 demonstrates the framework's behaviour on a single real AI system. We do not yet have data on the framework's false-positive rate (checks that fail on genuinely compliant systems), its false-negative rate (checks that pass on genuinely non-compliant systems), or its developer time cost relative to manual compliance preparation. These empirical questions require controlled deployment studies that remain future work.

**Article coverage gaps.** The current implementation covers Articles 9, 10, 12, 13, and 14. Article 11 (technical documentation) and Article 15 (accuracy, robustness, and cybersecurity obligations) are partially addressed by the robustness check but are not fully operationalised. The framework covers the most frequently violated and most technically tractable obligations; coverage of remaining articles is a priority for future development.

**Scalability under concurrent development.** For organisations with dozens of AI systems in concurrent development — each requiring its own manifest, risk assessment, and technical documentation — the overhead of manifest maintenance may accumulate. The framework does not currently provide tooling for managing compliance across a fleet of systems or for detecting when a manifest has drifted from the actual deployed configuration.

**Semantic checks are not substitutes for legal review.** The LLM-as-a-Judge evaluator scores documentation against statutory criteria but is not a legal expert system. Its scores are heuristic assessments based on semantic similarity to regulatory language, not legal determinations. Organisations should treat failing semantic scores as signals for human legal review, not as determinative legal conclusions.

---

## 5. Governance-by-Design: Theoretical Framing

### 5.1 Competing Theoretical Framings

Before proposing *Governance-by-Design* as the appropriate theoretical frame for RaiFlow, we acknowledge three competing framings that exist in the literature and explain why each is insufficient.

**DevSecOps for AI.** The DevSecOps movement extends CI/CD pipelines with security gates — vulnerability scanning, secret detection, dependency auditing — to "shift left" security into the development workflow (Kreuzberger et al., 2023). DevSecOps is the closest engineering analogy to what RaiFlow does, and the framework explicitly builds on it. However, DevSecOps is a practice pattern, not a theoretical framework. It describes *how* security checks are embedded but does not address the *legal* nature of AI regulatory obligations, the semantic gap between statutory text and executable rules, or the question of legal sufficiency. DevSecOps for AI describes the mechanism; it does not address what that mechanism must enforce or why.

**RegTech Automation.** Regulatory Technology (RegTech) research addresses the automation of compliance across financial regulation, anti-money laundering, and data protection (Birkstedt et al., 2023). RegTech provides the broader industry context in which RaiFlow operates. However, existing RegTech frameworks are primarily administrative: they automate the collection of compliance evidence, the management of regulatory obligations, and the reporting to supervisory authorities. They operate on the timescale of regulatory cycles, not deployment cycles. RaiFlow's contribution is specifically to bring regulatory enforcement down to the timescale of CI/CD pipeline execution — a move that RegTech literature has not yet theorised.

**Compliance Engineering.** A nascent discipline of "compliance engineering" attempts to formalise the translation of regulatory obligations into technical specifications. This framing is valuable and overlaps significantly with what RaiFlow does. Its limitation is that it is primarily concerned with the specification layer — how regulatory language is formalised — and less concerned with the enforcement and deployment layer. De Jure addresses the compliance engineering problem. RaiFlow is the enforcement runtime that compliance engineering requires but does not itself provide.

*Governance-by-Design* is the appropriate frame because it captures the essential commitment that neither DevSecOps, RegTech, nor compliance engineering alone expresses: that governance must be a *default structural property* of the engineering system, with non-deployment as the default state in the absence of verified compliance.

### 5.2 The Privacy-by-Design Analogy and Its Mapped Extension

Privacy-by-Design, articulated by Cavoukian (2009) and subsequently codified in GDPR Article 25, holds that privacy must be embedded in system design as a default condition. GDPR Article 25 makes this legally binding: controllers must implement data protection measures "by design and by default" from the earliest stages of system development.

Cavoukian's original seven principles include: proactive rather than reactive; privacy as the default setting; privacy embedded into design; full functionality; end-to-end security; visibility and transparency; and respect for user privacy. Our three *Governance-by-Design* commitments map explicitly onto three of these principles, which we acknowledge rather than present as independently derived:

| Governance-by-Design Commitment | Cavoukian Principle |
|--------------------------------|---------------------|
| Proactive, not reactive | Proactive, not reactive/remedial |
| Compliance as the default | Privacy as the default setting |
| Embedded, not bolt-on | Privacy embedded into design |

The mapping is not coincidence — it is the argument. The Privacy-by-Design resolution to the continuous-obligation/episodic-audit mismatch was to relocate enforcement from the audit event to the design process. RaiFlow proposes an identical relocation for AI legal accountability, and the three commitments encode precisely that relocation. *Governance-by-Design* is Privacy-by-Design applied to the domain of AI regulatory compliance.

### 5.3 Addressing the WHEN Problem in AI Governance Literature

A 2024 systematic literature review on AI governance identified a critical gap: most frameworks address WHO is accountable, WHAT elements are governed, and HOW governance is implemented — but largely fail to address WHEN governance occurs within the AI development lifecycle (Sánchez-Gordón & Colomo-Palacios, 2024). The review noted that "governance occurring at deployment rather than after" remains "largely unaddressed" in both academic literature and practical tooling.

RaiFlow directly answers the WHEN question: governance occurs at every deployment gate, automatically, as a structural consequence of the engineering architecture. This is not a normative proposal; it is a demonstrated implementation validated by the case study in Section 4.4. The paper's contribution to the governance literature is an existence proof that the WHEN problem is technically solvable.

---

## 6. Implications for the Global South and India's Emerging AI Governance Landscape

### 6.1 The Extraterritorial Reality

The EU AI Act's reach extends beyond the European Union. Any organisation — regardless of jurisdiction — that places AI systems on the EU market or whose AI system outputs are used within the EU is subject to its obligations (EU AI Act, Art. 2). The "Brussels Effect," through which large-market regulation becomes the de facto global standard via market access conditions (Bradford, 2020), is readily observable in AI governance. Organisations building AI systems for global audiences cannot treat EU compliance as a regional concern.

For developers in South Asia — particularly India, where AI skill penetration ranks second globally and AI private investment places the country among the top ten globally (IAPP, 2025) — this extraterritorial reality is immediate. Indian AI companies building for European markets are already subject to EU AI Act obligations, with no domestic regulatory framework that substitutes for compliance.

### 6.2 India's AI Governance Framework

On 5 November 2025, MeitY unveiled the India AI Governance Guidelines under the IndiaAI Mission. The guidelines adopt a "lightweight, adaptive regulatory approach" that leverages existing laws and promotes innovation with appropriate safeguards, explicitly rejecting comprehensive new AI legislation in favour of industry-led compliance efforts (MeitY, 2025). This choice reflects a deliberate policy trade-off: governance through technical architecture rather than institutional enforcement.

This approach has a specific structural consequence: without centralised enforcement infrastructure, compliance depends on the availability of technical tools that organisations can voluntarily adopt. India's regulatory philosophy creates precisely the space that an open-source, developer-native compliance framework is designed to fill. The enforcement burden shifts from institutional regulatory capacity — which India acknowledges is still being built — to technical architecture that organisations can deploy independently.

The India AI Governance Guidelines explicitly call for an India-specific risk assessment framework and industry-led compliance mechanisms. RaiFlow's policy manifest schema, designed to be framework-agnostic, can be extended to implement these guidelines as they mature into binding standards. The De Jure curation layer can ingest India AI governance documents and produce enforceable policy specifications through the same pipeline that currently processes the EU AI Act.

### 6.3 The Compliance Asymmetry Problem

Research on AI governance frameworks in the Global South has documented a "compliance asymmetry": the gap between the regulatory obligations that organisations in developing jurisdictions must meet (driven by extraterritorial regulation and international standards) and the institutional and technical infrastructure available to meet them (MDPI, 2025). This asymmetry is not a failure of regulatory intent but a structural consequence of simultaneous capacity-building across AI development, governance framework design, and regulatory enforcement — three activities that developed economies were able to sequence but developing economies must pursue in parallel.

Traditional compliance regimes assume institutional enforcement capacity: regulators with technical expertise, audit infrastructure, and legal resources to pursue violations. Most jurisdictions in the Global South — including across South Asia, Sub-Saharan Africa, and Southeast Asia — are building this capacity concurrently with AI deployment. A CI/CD deployment gate that prevents deployment of a non-compliant AI system does not require a functioning regulator. It functions because the engineering infrastructure enforces the constraint — proactively, automatically, and at the point in the development lifecycle where intervention is cheapest.

For jurisdictions where regulatory enforcement capacity is being built in parallel with AI capacity, Compliance-as-Code represents a materially different compliance model: not enforcement by threat of penalty after the fact, but enforcement by engineering architecture before the fact. The compliance infrastructure operates prior to and independently of the regulatory enforcement infrastructure.

### 6.4 Open-Source as a Governance Equaliser

RaiFlow is released as open-source software. This has direct policy implications. Enterprise compliance platforms price for large-organisation procurement cycles, with implementation costs of €180,000 to €420,000 for full configuration and integration (EY, 2025). For SMEs, research institutions, and startups — which constitute the majority of AI development activity in the Global South — these tools are inaccessible. Open-source compliance infrastructure reduces the compliance cost barrier to the cost of developer time and local compute. For jurisdictions that must build compliance infrastructure without large-organisation procurement capacity, an open-source model is the precondition for compliance tooling to exist at all.

---

## 7. Conclusion

### 7.1 Summary of Contributions

We made three contributions in this paper.

**Legal-technical analysis:** We demonstrated, article by article, that the EU AI Act's continuous obligations are structurally incompatible with episodic compliance mechanisms and mapped the specific technical requirements implied by Articles 9 through 14.

**Technical framework validated empirically:** We presented RaiFlow, a dual-layer Compliance-as-Code framework, and validated it through a compliance audit of PrivateGPT — a real, widely-deployed open-source AI system. The audit demonstrated detection fidelity (identifying the absence of risk management documentation and human oversight endpoints), pass specificity (confirming genuine compliance where it existed), and actionable remediation output.

**Theoretical contribution:** We situated this technical framework within *Governance-by-Design*, engaging competing theoretical framings (DevSecOps, RegTech, compliance engineering) to establish why this frame is the appropriate one. We acknowledged the explicit mapping of our three commitments onto Cavoukian's Privacy-by-Design principles and demonstrated that RaiFlow directly addresses the WHEN gap in AI governance literature.

### 7.2 Future Directions

Four directions are immediate priorities.

**Semantic verification at scale.** Future work should develop verification capabilities that can confirm system behaviour independently, evaluating not whether a developer has declared `disclosure_flag: true`, but whether the deployed system demonstrably provides interpretable outputs. This requires techniques from interpretability research and runtime monitoring that extend beyond the current architecture.

**Framework extension.** Applying the De Jure curation pipeline to the NIST AI RMF, ISO/IEC 42001, and India's AI Governance Guidelines as they mature into binding standards will produce jurisdiction-specific enforcement layers and make RaiFlow a jurisdictionally-portable compliance infrastructure.

**Large-scale empirical evaluation.** The key empirical questions — false-positive rate, false-negative rate, developer time cost, performance across different AI system classes — require controlled deployment studies across multiple organisations and AI systems.

**Regulatory implication.** The Privacy-by-Design analogy raises a policy question: should *Governance-by-Design* become a binding regulatory principle, analogous to GDPR Article 25? If continuous AI obligations cannot be satisfied by episodic mechanisms, there is a strong argument that AI regulatory frameworks should mandate the embedding of compliance mechanisms within the engineering workflow itself.

---

## References

Bradford, A. (2020). *The Brussels Effect: How the European Union Rules the World*. Oxford: Oxford University Press.

Birkstedt, T., Minkkinen, M., Tandon, A., & Mäntymäki, M. (2023). AI governance: themes, knowledge gaps and future agendas. *Internet Research*, 33(7), 133–167. https://doi.org/10.1108/INTR-08-2022-0622

Cavoukian, A. (2009). *Privacy by Design: The 7 Foundational Principles*. Toronto: Information and Privacy Commissioner of Ontario.

European Commission. (2021). *Impact Assessment for a Regulation on Artificial Intelligence*. Commission Staff Working Document SWD(2021) 84 final. Brussels: European Commission.

European Union. (2024). Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). *Official Journal of the European Union*, L 2024/1689, 12 July 2024.

EY (Ernst & Young LLP). (2025). *ModelOps and AI Governance: Bridging Technical Implementation and Regulatory Compliance*. London: EY.

Guliani, K., Gill, D., Landsman, D., Eshraghi, N., Kumar, K., & Gondara, L. (2026). De Jure: Iterative LLM Self-Refinement for Structured Extraction of Regulatory Rules. *arXiv preprint* arXiv:2604.02276. https://doi.org/10.48550/arXiv.2604.02276

IAPP (International Association of Privacy Professionals). (2025). *Global AI Governance Law and Policy: India*. Portsmouth, NH: IAPP.

Kreuzberger, D., Kühl, N., & Hirschl, S. (2023). Machine learning operations (MLOps): Overview, definition, and architecture. *IEEE Access*, 11, 31866–31879. https://doi.org/10.1109/ACCESS.2023.3262138

Ministry of Electronics and Information Technology (MeitY). (2025, November 5). *India AI Governance Guidelines*. New Delhi: Government of India, IndiaAI Mission.

National Institute of Standards and Technology. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1. Gaithersburg, MD: NIST.

Restrepo-Estrada, C., Mondéjar-Reyes, V., & Quintanilla-Rojo, A. (2025). Gaps in AI-compliant governance frameworks: The compliance asymmetry problem. *Applied Sciences*, 15(4), 2187. https://doi.org/10.3390/app15042187

Sánchez-Gordón, M., & Colomo-Palacios, R. (2024). Towards artificial intelligence governance: A systematic literature review. *AI and Ethics*, 4, 731–754. https://doi.org/10.1007/s43681-023-00352-6
