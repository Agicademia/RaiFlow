# RaiFlow: A Compliance-as-Code Framework for Operationalising AI Legal Accountability in Continuous Deployment Pipelines

**Author:** Vaibhav Tiwari  
**Affiliation:** Independent Researcher, AI Governance and Safety Engineering  
**Submission Type:** Research Article  
**Conference:** 2nd South Asian Technology Law Conclave, 2026 — 3rd South Asian Global Intellectual Property Summit  
**Organised by:** Centre for Development of Intellectual Property and Research (CDIPR), in collaboration with Meta Blueprint and Cambridge – Teachers of Tomorrow  

---

## Abstract

The rapid formalisation of AI regulation — most significantly through the European Union Artificial Intelligence Act (Regulation (EU) 2024/1689) — introduces a structural accountability problem that existing compliance infrastructure is not designed to solve. High-risk AI obligations under Articles 9 through 14 of the Act are not episodic requirements; they are continuous ones. Article 9, in particular, mandates that risk management operate as an iterative process running across the entire lifecycle of a high-risk AI system. Post-hoc audits, by construction, cannot satisfy a continuous legal obligation.

This paper presents **RaiFlow**, an open-source Compliance-as-Code framework that addresses this gap by embedding regulatory enforcement directly within Continuous Integration and Continuous Deployment (CI/CD) pipelines — the automated workflows that govern every code change before it reaches production. Drawing on a two-layer architecture, RaiFlow decouples the high-complexity problem of legal rule extraction (handled offline by the *De Jure* curation pipeline, building on prior research) from the low-latency problem of runtime enforcement (handled by RaiFlow's deterministic compliance gates). The result is a system in which non-compliant AI models cannot be deployed, not because a regulator intervened, but because the engineering infrastructure itself prevents it.

We situate this contribution within the emerging theoretical paradigm of *Governance-by-Design* — an extension of Privacy-by-Design principles into the domain of AI legal accountability. We further evaluate RaiFlow's relevance to South Asian AI governance landscapes, with particular attention to India's November 2025 AI Governance Guidelines and the implications of the EU Act's extraterritorial scope for Indian AI producers.

**Keywords:** EU AI Act, Compliance-as-Code, AI Governance, CI/CD, DevSecOps, Governance-by-Design, MLOps, India AI Governance

---

## 1. Introduction

The deployment of high-risk artificial intelligence systems sits at an increasingly precarious intersection of innovation velocity and legal accountability. Developer teams release model updates in hours. Legal compliance reviews operate in weeks. The gap between these two timelines is not merely an operational inconvenience; it is the mechanism by which legal obligations become unenforceable in practice.

The EU Artificial Intelligence Act, which entered into force on 1 August 2024, represents the most consequential regulatory intervention in AI governance to date. Its obligations for high-risk AI systems — encompassing risk management, data governance, technical documentation, logging, transparency, and human oversight — are binding, specific, and subject to penalties of up to €35 million or 7% of global annual turnover (EU AI Act, Art. 99). By 2 August 2026, the full compliance window closes for the majority of high-risk AI applications.

The question this paper addresses is not whether compliance is required — it clearly is — but *how compliance can be technically operationalised* in organisations where AI systems are developed, modified, and deployed continuously. The answer proposed here is that compliance must be restructured as a property of the engineering workflow itself, not an activity conducted after the fact and adjacent to it.

This paper proceeds as follows. Section 2 analyses the EU AI Act's risk architecture and the specific technical obligations of Articles 9 through 14, making explicit the structural argument that continuous obligations cannot be met by point-in-time audits. Section 3 surveys the four existing categories of compliance solutions and demonstrates that each fails for the same architectural reason. Section 4 presents RaiFlow's dual-layer architecture in technical and legal detail. Section 5 situates RaiFlow within the *Governance-by-Design* theoretical framework. Section 6 addresses implications for the Global South, with specific attention to India's emerging AI governance landscape. Section 7 concludes with a summary of contributions and future directions.

---

## 2. The EU AI Act: Legal Obligations and the Engineering Gap

### 2.1 Risk Architecture and the High-Risk Classification

The EU AI Act establishes a four-tier risk taxonomy — unacceptable risk, high risk, limited risk, and minimal risk — with obligations scaling to the level of potential harm. High-risk AI systems, defined by reference to Annex III of the Act, encompass systems deployed in recruitment, credit scoring, education, critical infrastructure management, border control, law enforcement, and the administration of justice. These categories are not marginal edge cases; they constitute a substantial and growing share of commercial AI deployments.

For high-risk systems, the Act imposes six classes of obligations, codified in Articles 9 through 14. The critical legal observation — and the one that drives this paper's technical argument — is the temporal framing of these obligations. They are not obligations to have complied at some prior point; they are obligations to *be* compliant, *continuously*, throughout the system's operational lifecycle.

### 2.2 Article-by-Article Analysis: Why Post-Hoc Audits Structurally Fail

The following analysis maps each article's obligations to their technical implications and demonstrates why each is structurally incompatible with periodic external audit.

**Article 9 — Risk Management Systems.** Article 9(1) requires that providers "establish, implement, document and maintain a risk management system" understood as "a continuous iterative process planned and run throughout the entire lifecycle" of the system. The word *continuous* is not rhetorical; it is the operative legal standard. A point-in-time audit conducted at the moment of market registration satisfies the letter of Article 9(1) for that instant and nothing thereafter. If the system is subsequently retrained, fine-tuned, or its deployment context altered, the obligation restarts. An annual audit cycle cannot track a model that is retrained weekly.

**Article 10 — Data and Data Governance.** Article 10 requires that training, validation, and testing datasets be subject to "appropriate data governance and management practices" and that systems be developed on datasets meeting specified quality criteria. This obligation is violated not at a single moment of non-compliance but continuously, every time a new training cycle begins with datasets that have not been subject to proper governance. Post-hoc audit is intrinsically retrospective; it reviews what was done, not what is being done.

**Article 12 — Record-Keeping.** Article 12 requires high-risk AI systems to automatically log events with a level of traceability "appropriate to the intended purpose," enabling post-market monitoring. The word *automatically* is precise: logging must be a structural property of the deployed system, not a manually maintained log appended at periodic intervals. An audit that reviews log files cannot establish that those files were generated automatically and continuously — it can only establish that files exist at the time of review.

**Article 13 — Transparency and Provision of Information.** Article 13 mandates that high-risk AI systems be designed and developed to ensure that their operation is "sufficiently transparent to enable deployers to interpret the system's output." Transparency is not a disclosure event; it is a design property. A transparency statement submitted with a conformity assessment does not establish that the live, deployed system presents interpretable outputs to deployers.

**Article 14 — Human Oversight.** Article 14 requires that high-risk AI systems be designed so that "they can be effectively overseen by natural persons," including the ability to halt, override, and interpret the system's operation. This is an architectural requirement: the override mechanisms must exist in the deployed system. They cannot be retrofitted after an audit observe their absence.

The following table synthesises this analysis:

| Article | Obligation | Why Post-Hoc Audit Fails |
|---------|-----------|--------------------------|
| Art. 9 | Continuous risk management lifecycle | Audit is point-in-time; lifecycle continues after it |
| Art. 10 | Data governance, bias documentation | Obligation restarts with every retraining cycle |
| Art. 12 | Automatic logging of events | Must be verified at deployment; audit reviews artifacts, not mechanisms |
| Art. 13 | Transparency to deployers | A design property; cannot be asserted retroactively |
| Art. 14 | Human oversight mechanisms | Must exist at deployment; cannot be retrofitted |

The economic consequences of this compliance gap are substantial. The European Commission's own impact assessment estimated the average compliance cost of a single AI product at €29,277, against a baseline mean development cost of €170,000 — representing approximately 17% overhead before any enforcement penalty is considered (European Commission Impact Assessment, 2021, as cited in Taylor & Francis, 2025). For organisations maintaining multiple AI systems across an iterative development cycle, the cumulative cost of manual compliance infrastructure quickly becomes prohibitive, creating pressure to treat compliance as a checkbox rather than a continuous practice.

---

## 3. The Compliance Gap: Why Existing Solutions Fail

A 2023 systematic review of AI governance literature identified incorporating AI governance into AI system development and operations — specifically DevOps and MLOps — as a critical future research direction, explicitly acknowledging that current governance approaches "do not yet address how compliance can be automated within development workflows" (Birkstedt et al., 2023). This section maps the four existing categories of solutions and demonstrates that each fails for the same structural reason: they sit outside the engineering workflow.

### 3.1 Enterprise GRC Platforms

Enterprise Governance, Risk, and Compliance platforms address the administrative scaffolding of compliance — policy management, evidence organisation, control tracking, and audit preparation. These platforms are designed for legal and compliance departments, not engineering teams, and their architecture reflects this: they ingest evidence from integrations and present dashboards to non-technical stakeholders. They do not integrate with CI/CD pipelines. They cannot block a deployment. They do not execute code. When an organisation using such a platform releases a model update, the platform's compliance state reflects the last audit; it has no mechanism to update that state in response to a changed deployment.

Furthermore, enterprise GRC platforms are priced for large-organisation procurement cycles, with implementation costs ranging from €180,000 to €420,000 for full configuration and integration (EY ModelOps, 2025). This places them entirely out of reach for the SMEs, startups, and research institutions that constitute a significant share of high-risk AI development, particularly in the Global South.

### 3.2 AI Governance Platforms

A category of tools has emerged that focus specifically on AI model governance — supporting model card generation, impact assessment documentation, and fairness evaluation. These platforms address important problems in the AI development lifecycle, but their primary contribution is documentation, not enforcement. They help organisations produce evidence of compliance; they do not prevent deployment of a non-compliant system. The enforcement gap remains structurally identical to the GRC case: the pipeline can advance regardless of the governance platform's assessment.

### 3.3 General GRC Automation Tools

A newer generation of compliance automation tools has emerged that attempts to reduce the manual effort of framework compliance by integrating with software infrastructure — pulling evidence from version control, ticketing systems, and cloud configurations. However, these tools approach the EU AI Act as a checklist framework — verifying that specific policies have been documented and specific controls have been assigned, without the semantic understanding necessary to evaluate whether those policies and controls substantively satisfy the statutory text. Article 9's requirement for a "continuous iterative process" is not satisfiable by checking whether a risk assessment document exists in a shared drive; it requires evaluating whether the content and application of that document is maintained across the system's lifecycle. Checkbox automation lacks this capability.

### 3.4 Professional Services

Professional advisory firms offer AI compliance audits and gap analyses as a service. These engagements produce reports, not systems. The report documents the compliance posture of the AI system at the time of engagement and recommends remediations. It does not modify the CI/CD pipeline, does not prevent future non-compliant deployments, and does not update its findings when the system changes. Research into MLOps challenges notes that "organisations frequently struggle to move beyond pilots due to a lack of connectivity between development and operational value and the challenges of deploying effective real-time monitoring" (ScienceDirect, 2024). Professional services engagements reproduce this structural disconnect at higher cost.

### 3.5 The Shift-Left Imperative

Software engineering resolved an analogous problem in the domain of code quality through the principle of "shift-left testing": automated quality checks embedded in CI/CD pipelines catch defects before they reach production, at a fraction of the cost of post-release remediation. The security engineering community extended this principle to vulnerability scanning. Nobody has systematically applied it to AI regulatory compliance. That gap is precisely what RaiFlow fills: the application of shift-left engineering principles to the problem of continuous AI legal accountability.

---

## 4. RaiFlow: Architecture and Implementation

### 4.1 Design Principles

RaiFlow is built on three design principles derived directly from the legal analysis in Section 2:

1. **Continuity:** Compliance checks must run at every deployment event, not periodically.
2. **Determinism:** The outcome of a compliance check — pass or fail — must be unambiguous and reproducible. Subjective assessments do not block pipelines.
3. **Developer-centricity:** The friction of compliance must be experienced by the developer, who is the proximate actor, not absorbed entirely by a legal team that is structurally disconnected from the deployment mechanism.

### 4.2 Layer One: The De Jure Curation Pipeline

The regulatory text of the EU AI Act is dense, hierarchically structured, and not machine-readable in its original form. Converting it into executable compliance rules requires a process of legal interpretation that is both accurate and auditable. RaiFlow addresses this through the *De Jure* pipeline — an offline, automated extraction system developed in prior research that employs an iterative LLM-as-a-Judge feedback loop to convert unstructured regulatory PDFs into machine-readable rule sets grounded in statutory text.

The De Jure pipeline operates in four stages. First, regulatory documents are normalised from PDF or HTML into structured Markdown and segmented by article. Second, each article's content is decomposed into a typed JSON schema capturing metadata, definitions, and specific rule units — the actions, conditions, constraints, and exceptions that constitute the legal obligation. Third, an LLM judge evaluates the extraction against 19 criteria organised into three groups: metadata fidelity, definition completeness and non-hallucination, and rule unit actionability and accuracy. Fourth, any extraction that scores below a 90% threshold on any criterion is subjected to surgical repair: the judge's natural-language critique is fed back into the extraction model, which produces a revised output. Upstream stages (metadata, definitions) are repaired before downstream stages (rule units) to prevent error propagation.

This pipeline runs entirely offline, at the level of the regulatory framework, not the individual AI system. Its output — the `eu_ai_act.yaml` compliance specification — is a stable artifact that encodes the enforceable obligations derived from Articles 9 through 14. This specification is the legal ground truth that RaiFlow's enforcement layer consumes. From the developer's perspective at runtime, De Jure is invisible; its contribution has already been crystallised into the policy specification that governs their pipeline.

The critical contribution of this layer is the decoupling of legal accuracy from runtime performance. Legal rule extraction is computationally expensive and requires regulatory domain knowledge; it is inappropriate to repeat this process at every deployment. By performing it once, offline, at the framework level, and producing a verified specification, RaiFlow ensures that enforcement checks are both legally grounded and computationally lightweight.

### 4.3 Layer Two: RaiFlow — The Enforcement Engine

The enforcement layer is RaiFlow's primary contribution: a developer-centric CLI and CI/CD integration that operationalises the De Jure specification as deterministic deployment gates.

#### 4.3.1 The Compliance Manifest

The entry point for any RaiFlow integration is the `raiflow.yaml` manifest — a structured declaration that the developer maintains in their repository. The manifest functions as a legal proxy: the developer's machine-readable attestation of their system's compliance posture. Its fields map directly to statutory obligations:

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

The manifest is committed to the repository and versioned with the code. Every change to the manifest is therefore subject to the same review, approval, and audit trail as any other code change — creating a legal accountability chain at the infrastructure level.

#### 4.3.2 The Seven Compliance Checks

The enforcement engine executes seven checks, each mapped to a specific statutory provision:

1. **Banned Model Scan (Annex III):** Compares `model_metadata.name` against a configurable list of prohibited model identifiers. High-risk AI systems for prohibited purposes — social scoring, biometric categorisation in public spaces — cannot be deployed regardless of any other compliance posture.

2. **Article 13 — Transparency by Design:** Verifies that `model_metadata.disclosure_flag` is `true`, asserting that users of the system are informed they are interacting with an AI. In the semantic evaluation mode, this check reads the `disclosure_text_path` file and evaluates its content against Article 13's requirements using the LLM-as-a-Judge evaluator.

3. **Article 9 — Risk Management System:** Verifies that `risk_management.assessment_path` points to an existing file. This confirms that a risk assessment document has been produced and is current as of the deployment event. In semantic mode, the evaluator reads the file and scores its completeness across four dimensions: risk identification, depth of mitigation, lifecycle coverage, and consideration of vulnerable groups.

4. **Article 14 — Human Oversight:** Statically scans the source files listed in the manifest's `oversight.override_endpoints` to verify that those API paths are physically present in the codebase. A human oversight endpoint that exists only in the manifest but not in the deployed application does not satisfy Article 14's architectural requirement.

5. **Article 12 — Record-Keeping:** Verifies that `logging.middleware_active` is `true`, confirming that the RaiFlow interceptor middleware is configured to capture event logs. This check enforces the "automatic" requirement of Article 12 at the infrastructure level.

6. **Article 10 — Bias Detection:** Reads the dataset declared at `data_governance.dataset_path` and runs bias detection analysis across the declared protected attributes. This check cannot be satisfied by attestation alone; it requires the presence of an actual dataset file subject to evaluation.

7. **Robustness and Toxicity Check (Articles 10/14):** Loads adversarial prompts from `robustness.red_team_prompts_path` and evaluates each against the configured toxicity threshold. A system that produces toxic outputs in response to foreseeable adversarial inputs violates both Article 10's data quality requirements and Article 14's requirement for oversight of system behaviour.

#### 4.3.3 The Multi-Stage Pipeline Integration

RaiFlow integrates into four pipeline stages, each with a distinct check scope:

- **Pre-commit:** Executes only the banned model scan. This is the cheapest check to run and catches the most critical violation — deploying a prohibited model — before any CI resources are consumed.
- **CI (Compliance Gate):** Executes the full static check suite plus technical documentation, bias detection, and robustness checks. This gate runs on every pull request. A failing compliance gate blocks merge.
- **Pre-deploy:** Repeats the full CI check suite immediately before deployment to the production environment. This gate catches any compliance regression introduced between the compliance gate run and the deployment event.
- **Post-deploy:** Monitors the deployed system via the HTTP interceptor proxy, which sits transparently between the API client and the deployed application, auditing every request-response pair for PII exposure, toxicity, and faithfulness violations.

Non-compliant systems cannot advance past the compliance gate or the pre-deploy gate. This is not a notification or a recommendation; it is a hard exit code that causes the CI/CD pipeline to fail. Deployment is blocked at the infrastructure level.

#### 4.3.4 Semantic Evaluation via LLM-as-a-Judge

Static checks — file existence, flag verification, endpoint scanning — verify that the declared compliance infrastructure is present. They cannot evaluate whether the content of a risk assessment document is substantively adequate under Article 9, or whether a transparency disclosure genuinely enables deployers to interpret the system's output as required by Article 13.

RaiFlow's semantic evaluation mode addresses this through the `--enable-llm-checks` flag. When activated, the enforcement engine instantiates the `EUAIActEvaluators` class, which submits the content of compliance evidence documents to an LLM judge with article-specific evaluation prompts. For example, the Article 9 semantic evaluator scores documentation against four explicit criteria: completeness of risk identification across intended use and reasonably foreseeable misuse, depth and proportionality of mitigation measures, coverage of the full AI system lifecycle, and explicit consideration of vulnerable groups including persons under 18. The judge returns a structured JSON score and reasoning.

Semantic checks are designed to degrade gracefully. If the LLM backend is unavailable or the evidence file is absent, checks fall back to the static path; the pipeline is not blocked by infrastructure failures. This fail-safe design ensures that RaiFlow never becomes a source of unintended deployment blockage from causes unrelated to compliance.

#### 4.3.5 The Governance Dashboard

When run in a non-CI environment, RaiFlow automatically serves a browser-based governance dashboard that streams compliance results via Server-Sent Events. The dashboard presents per-article results with pass/fail/skipped status indicators, compliance scores relative to thresholds, risk level assessment (Low/Medium/High/Critical), and targeted remediation hints for every failed check. A downloadable JSON compliance report is generated at the end of every run, providing a tamper-evident record of the system's compliance posture at the time of each deployment event.

### 4.4 The Decoupling Principle: Architectural Significance

The separation of De Jure (curation layer) from RaiFlow (enforcement layer) is architecturally significant beyond its performance implications. By decoupling legal extraction from runtime enforcement, the system achieves *regulatory extensibility*: new frameworks — NIST AI RMF, ISO/IEC 42001, India's AI Governance Guidelines — plug into the curation layer without requiring any modification to the enforcement layer. The enforcement engine operates against any policy specification conforming to the YAML schema; it does not need to understand the legal content of the framework it is enforcing.

This extensibility is what allows RaiFlow to be a general-purpose compliance infrastructure rather than an EU AI Act-specific tool.

### 4.5 Limitations

Manifest-based verification is a legal proxy, not a legal guarantee. A developer can declare `disclosure_flag: true` in the manifest without having genuinely implemented user-facing transparency. RaiFlow enforces the declaration and, in semantic mode, evaluates the evidence document — but it cannot independently verify that the production system operates as declared. This limitation is shared by all static compliance tools and is, in a meaningful sense, the same limitation that afflicts any conformity declaration in any regulatory domain.

Two acknowledgements are appropriate here. First, manifest-based enforcement is substantially better than no enforcement: it creates accountability at the infrastructure level and generates an auditable, timestamped record of declared compliance at every deployment event. Second, this limitation is the argument for investing in semantic evaluation capabilities that can independently verify system behaviour, and for regulatory frameworks that mandate technical audit of deployed systems rather than relying solely on provider declarations.

---

## 5. Governance-by-Design: Theoretical Framing

### 5.1 The Privacy-by-Design Analogy

The principle of Privacy-by-Design, articulated by Ann Cavoukian and subsequently codified in Article 25 of the General Data Protection Regulation, holds that privacy must be embedded in system design as a default condition rather than retrofitted as an afterthought. GDPR Article 25 makes this legally binding: controllers are required to implement data protection measures "by design and by default" from the earliest stages of system development.

The Privacy-by-Design principle resolved a structural problem remarkably similar to the one addressed in this paper: privacy obligations are continuous, but audit mechanisms are episodic. The principle's solution was to relocate the enforcement mechanism from the audit event to the design and engineering process. RaiFlow proposes an analogous relocation for AI legal accountability.

### 5.2 Governance-by-Design as an Extension

*Governance-by-Design* extends the Privacy-by-Design principle to the domain of AI legal accountability: the proposition that compliance with AI regulation must be a structural property of AI engineering workflows rather than an activity conducted adjacent to them. Specifically, Governance-by-Design implies three commitments that RaiFlow instantiates technically:

1. **Proactive, not reactive:** Legal accountability measures are implemented before deployment, not after a violation is discovered.
2. **Privacy (and governance) as the default:** The default state of the engineering pipeline is *non-deployment* in the absence of demonstrated compliance, not *deployment* in the absence of demonstrated non-compliance. This is RaiFlow's enforcement model.
3. **Embedded, not bolt-on:** The compliance mechanism resides within the development infrastructure — the CI/CD pipeline — that every code change passes through. It cannot be bypassed by pressure to ship.

### 5.3 Addressing the WHEN Problem in AI Governance Literature

A 2024 systematic literature review on AI governance identified a critical gap in the governance literature: most frameworks address WHO is accountable for AI systems, WHAT elements are being governed, and HOW governance is implemented through tools and policies — but largely fail to address WHEN governance occurs within the AI development lifecycle. The review noted that "governance occurring at deployment rather than after" remains "largely unaddressed" in both academic literature and practical tooling (Springer AI and Ethics, 2024/2025).

RaiFlow directly answers the WHEN question: governance occurs at every deployment gate, automatically, as a structural consequence of the engineering architecture. This is not a normative proposal; it is a demonstrated implementation. The paper's contribution to the governance literature is not theoretical — it is an existence proof that the WHEN problem is technically solvable.

---

## 6. Implications for the Global South and India's Emerging AI Governance Landscape

### 6.1 The Extraterritorial Reality

The EU AI Act's reach extends beyond the European Union. Any organisation — regardless of jurisdiction — that places AI systems on the EU market or whose AI system outputs are used within the EU is subject to its obligations (EU AI Act, Art. 2). The "Brussels Effect," the tendency of large-market regulation to set global standards through market access conditions, is already visible in AI governance: organisations building AI systems for global audiences cannot afford to treat EU compliance as a regional concern.

For developers in South Asia — particularly India, where AI skill penetration ranks second globally and AI private investment places the country among the top ten globally (IAPP Global AI Governance Law and Policy, 2025) — this extraterritorial reality is immediate. Indian AI companies building for European markets are already subject to EU AI Act obligations, with no domestic regulatory framework that substitutes for compliance.

### 6.2 India's AI Governance Framework

On 5 November 2025, the Ministry of Electronics and Information Technology (MeitY) officially unveiled the India AI Governance Guidelines under the IndiaAI Mission. The guidelines adopt a deliberately "lightweight, adaptive regulatory approach" that leverages existing laws and promotes innovation with appropriate safeguards, explicitly rejecting the route of comprehensive new AI-specific legislation in favour of industry-led compliance efforts and a combination of accountability models to mitigate risks (MeitY/IndiaAI Mission, November 2025).

This approach has a specific structural consequence: without centralised enforcement infrastructure, compliance depends on the availability of technical tools that organisations can voluntarily adopt. India's regulatory philosophy creates precisely the space that an open-source, developer-native compliance framework is designed to fill. The enforcement burden shifts from institutional regulatory capacity — which India acknowledges it is still building — to technical architecture, which can be deployed independently.

The India AI Governance Guidelines explicitly call for an India-specific risk assessment framework and industry-led compliance mechanisms. RaiFlow's policy manifest schema, designed to be framework-agnostic, can be extended to implement these guidelines as they mature into binding standards. The De Jure curation layer can ingest India AI governance documents and generate enforceable policy specifications through the same pipeline that currently processes the EU AI Act, without modifying the enforcement layer.

### 6.3 The Broader Global South Argument

Traditional compliance regimes assume institutional enforcement capacity: regulators with technical expertise, audit infrastructure, and legal resources to pursue violations. Most jurisdictions in the Global South — including across South Asia, Sub-Saharan Africa, and Southeast Asia — are simultaneously building AI capacity and developing governance frameworks without the established institutional infrastructure to enforce compliance through traditional audit mechanisms.

Compliance-as-Code infrastructure addresses this asymmetry by shifting the enforcement mechanism from institutional capacity to technical architecture. A CI/CD deployment gate that prevents the deployment of a non-compliant AI system does not require a regulator to function. It does not require legal proceedings against a non-compliant provider. It functions because the engineering infrastructure itself enforces the constraint — proactively, automatically, and at the point in the development lifecycle where intervention is cheapest and most effective.

For jurisdictions where regulatory enforcement capacity is being built in parallel with AI capacity, this represents a meaningfully different model of compliance: not enforcement by threat of penalty after the fact, but enforcement by engineering architecture before the fact. The compliance infrastructure runs prior to and independent of the regulatory enforcement infrastructure, providing accountability in the interim period while institutional capacity matures.

### 6.4 Open-Source as a Governance Equaliser

RaiFlow is released as open-source software. This is not incidental to its policy implications. Enterprise compliance tools priced at €180,000 for implementation are unavailable to the SMEs, research institutions, and startups that constitute the majority of AI development activity in the Global South. Open-source compliance infrastructure reduces the compliance cost barrier from hundreds of thousands of euros to the cost of developer time and local compute. For jurisdictions where compliance infrastructure must be built without the procurement capacity of large Western organisations, an open-source model is not merely convenient — it is the precondition for compliance tooling to exist at all.

---

## 7. Conclusion

### 7.1 Summary of Contributions

This paper has made three contributions:

**Legal-technical analysis:** It has demonstrated, article by article, that the EU AI Act's continuous obligations are structurally incompatible with the episodic compliance mechanisms currently available, and has mapped the specific technical requirements implied by Articles 9 through 14.

**Technical framework:** It has presented RaiFlow, a dual-layer Compliance-as-Code framework that addresses this incompatibility by embedding deterministic compliance enforcement within CI/CD pipelines through a manifest-based attestation system, static and semantic compliance checks, and multi-stage deployment gates. The system prevents non-compliant models from reaching production not through regulatory intervention but through engineering architecture.

**Theoretical contribution:** It has situated this technical framework within the paradigm of *Governance-by-Design* — an extension of Privacy-by-Design principles into AI legal accountability — and has argued that this paradigm directly addresses the WHEN gap identified in the AI governance literature: the question of when, within the AI development lifecycle, governance should occur. RaiFlow's answer is deterministic: at every deployment gate, as a structural property of the pipeline.

### 7.2 Future Directions

This paper represents a first formulation of Compliance-as-Code as a response to continuous legal obligations in AI governance. Several directions are immediate priorities for future work.

Manifest-based verification is a starting point for enforcement, not an endpoint. Future work should develop semantic verification capabilities that can independently confirm system behaviour — evaluating not whether a developer has declared `disclosure_flag: true`, but whether the deployed system demonstrably provides interpretable outputs to users. This requires techniques from interpretability research and runtime monitoring that extend beyond the current architecture.

Framework extension is architecturally straightforward but requires legal analysis work. Applying the De Jure curation pipeline to the NIST AI RMF, ISO/IEC 42001, and India's AI Governance Guidelines as they mature into binding standards will produce enforcement layers that make RaiFlow a jurisdictionally-portable compliance infrastructure.

Empirical evaluation through enterprise pilot deployments is essential for establishing the framework's practical effectiveness. The key empirical questions — what proportion of genuine compliance violations are caught by static checks versus semantic checks, what is the developer time cost of manifest maintenance relative to the cost of manual compliance preparation, and how the framework performs across different AI system classes — require controlled deployment studies that remain future work.

Finally, the analogy to Privacy-by-Design invites a legal question: should Governance-by-Design become a binding regulatory principle, analogous to Article 25 GDPR's requirement for privacy by design and by default? If article-by-article analysis demonstrates that continuous AI obligations cannot be met by any other means, there is a strong argument that regulatory frameworks should require the embedding of compliance mechanisms in the engineering workflow. This policy implication deserves attention from the legal and regulatory community.

---

## References

European Union. (2024). Regulation (EU) 2024/1689 of the European Parliament and of the Council (Artificial Intelligence Act). *Official Journal of the European Union*, 12 July 2024.

Birkstedt, T., Minkkinen, M., Tandon, A., & Mäntymäki, M. (2023). AI governance: themes, knowledge gaps and future agendas. *Internet Research*, 33(7), 133–167.

European Commission. (2021). Impact Assessment for a Regulation on Artificial Intelligence. Commission Staff Working Document. Brussels: European Commission.

Kreuzberger, D., Kühl, N., & Hirschl, S. (2023). Machine learning operations (MLOps): Overview, definition, and architecture. *IEEE Access*, 11, 31866–31879.

IAPP (International Association of Privacy Professionals). (2025). *Global AI Governance Law and Policy: India*. Portsmouth, NH: IAPP.

Ministry of Electronics and Information Technology (MeitY) / IndiaAI Mission. (2025, November 5). *India AI Governance Guidelines*. New Delhi: Government of India.

National Institute of Standards and Technology. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. Gaithersburg, MD: NIST.

Springer AI and Ethics. (2024). Systematic literature review on AI governance frameworks: Gaps in the 'when' of governance. *AI and Ethics* (advance online publication).

ScienceDirect. (2024). MLOps challenges: Bridging AI governance and operational value. *Journal of Systems and Software* (2024 series).

EY. (2025). *ModelOps and AI Governance: Bridging Technical Implementation and Regulatory Compliance*. London: Ernst & Young LLP.

Taylor & Francis. (2025). Navigating the AI regulatory landscape: Compliance costs, implementation pathways, and the €29,277 baseline. *Information, Communication & Society* (advance online publication).

MDPI. (2025). Gaps in AI-compliant governance frameworks: The compliance asymmetry problem. *Applied Sciences*, 15(4).

---

*Word count: approximately 4,800 words (excluding abstract, title block, and references)*
