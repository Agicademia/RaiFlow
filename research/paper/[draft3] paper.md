RaiFlow: A Compliance-as-Code Framework for Operationalising AI Legal Accountability in Continuous Deployment Pipelines

Vaibhav Satish
Indian Institute of Technology Madras

Abstract

The enforcement of AI-specific legal obligations, most notably under the EU AI Act (Regulation 2024/1689), presents a structural challenge that existing governance mechanisms have not resolved: regulatory text is written for lawyers, while AI systems are built by engineers. Post-hoc audits cannot match the velocity of iterative AI development, and static analysis tools lack the semantic capacity to interpret complex statutory language. The result is a persistent accountability gap between legal mandate and technical practice.
This paper presents a dual-layer architecture that directly addresses this gap through a principled decoupling of regulatory curation from regulatory enforcement. The first layer, De Jure, developed in prior research, functions as an offline extraction pipeline that employs an LLM-as-a-Judge feedback mechanism to convert unstructured regulatory PDFs into verified, machine-readable rule sets grounded in statutory text and legal metadata. Critically, De Jure operates entirely offline; its output is a curated compliance specification, not a runtime component.

The second layer, RaiFlow, is the primary contribution of this paper. RaiFlow consumes De Jure's curated rule sets and operationalises them as automated compliance gates embedded within CI/CD pipelines. Targeting EU AI Act Articles 9 through 14, covering risk management, data governance, logging, transparency, and human oversight, RaiFlow performs deterministic checks against a developer-declared system manifest and blocks deployment of non-compliant AI systems at the infrastructure level. Developers interact exclusively with RaiFlow at runtime; the legal extraction complexity is entirely abstracted.

This architecture realises what we term Governance-by-Design: the embedding of legal accountability as a structural constraint within AI engineering workflows, rather than an external audit performed after deployment. The paper validates this approach through a case study on EU AI Act compliance enforcement, analyses the implications of manifest-based verification as a legal proxy, and examines how this framework can inform emerging AI governance regimes across the Global South, including India's evolving AI regulatory landscape, where the challenge of translating legislative intent into enforceable technical standards is equally pressing.

Keywords: EU AI Act, AI Legal Accountability, Compliance-as-Code, Governance-by-Design, RegTech, CI/CD Compliance, AI Governance, Responsible AI Infrastructure, Global South AI Policy
Introduction
The deployment of high-risk artificial intelligence systems currently sits at an unsolved intersection of engineering velocity and legal accountability. Development teams release model updates in hours. Legal compliance reviews operate in weeks. That temporal gap is not merely an inconvenience; it is the mechanism by which legal obligations become structurally unenforceable in practice. The EU Artificial Intelligence Act entered into force on 1 August 2024 as the most consequential regulatory intervention in AI governance to date. Its obligations for high-risk AI systems, encompassing risk management, data governance, technical documentation, logging, transparency, and human oversight, are binding, specific, and enforceable through penalties reaching €35 million or 7% of global annual turnover (EU AI Act, Art. 99). By 2 August 2026, the full compliance window closes for the majority of high-risk AI applications.

The problem this paper addresses is the following: these obligations are continuous, but every available compliance mechanism is episodic. A compliance framework that misses this distinction will satisfy the letter of the law momentarily but fail it structurally. The question is not whether compliance is required (it clearly is) but how and when  compliance can be technically operationalised in organisations where AI systems are developed, modified, and deployed continuously.

Our answer is that compliance must be restructured as a deterministic property of the engineering workflow itself, enforced at the deployment gate, not inspected after the fact. We develop and demonstrate this argument through RaiFlow, an open-source Compliance-as-Code framework that we built to operationalise this approach.

This paper proceeds as follows. Section 2 analyses the EU AI Act's risk architecture and the continuous nature of Articles 9–14, demonstrating that post-hoc audits fail structurally, not merely in practice. Section 3 surveys the four existing categories of compliance solutions and identifies why each reproduces this same structural failure. Section 4 presents RaiFlow's dual-layer architecture in technical and legal detail. Section 5 situates RaiFlow within the Governance-by-Design theoretical framework and addresses the WHEN gap in AI governance literature. Section 6 evaluates implications for the Global South, with specific attention to India's November 2025 AI Governance Guidelines. Section 7 concludes.
The EU AI Act: Legal Obligations and the Temporal Gap
2.1 Risk Architecture and the High-Risk Classification
The EU AI Act establishes a four-tier risk taxonomy, unacceptable risk, high risk, limited risk, and minimal risk, with obligations scaling to the degree of potential harm. High-risk systems are defined by reference to Annex III of the Act and include systems deployed in recruitment, credit scoring, education, critical infrastructure management, border control, law enforcement, and the administration of justice. These are not marginal edge cases; they constitute a substantial and rapidly expanding share of commercial AI deployments.

For high-risk systems, the Act imposes six classes of obligations codified in Articles 9 through 14. The critical legal observation driving this paper's argument is the temporal framing of these obligations. They are not obligations to have complied at a prior point; they are obligations to be compliant, continuously, throughout the system's operational lifecycle.

2.2 Article-by-Article Analysis: The Structural Failure of Post-Hoc Audits
We now map each article's obligations to their technical implications and demonstrate why each is structurally incompatible with periodic external audit.

Article 9 [Risk Management Systems]: Article 9(1) requires providers to "establish, implement, document and maintain a risk management system" understood as "a continuous iterative process planned and run throughout the entire lifecycle" of the system. The word continuous is not rhetorical; it is the operative legal standard. A point-in-time audit conducted at market registration satisfies Article 9(1) for that instant only. If the system is subsequently retrained, fine-tuned, or its deployment context altered, the risk management obligation resets. An annual audit cycle cannot legally track a model that is retrained weekly.

Article 10 [Data and Data Governance]: Article 10 requires that training, validation, and testing datasets be subject to "appropriate data governance and management practices." This obligation is violated not at a single moment of non-compliance but continuously, every time a new training cycle begins with datasets not subject to proper governance. Post-hoc audit is intrinsically retrospective: it reviews what was done, not what is being done.

Article 12 [Record-Keeping]: Article 12 requires high-risk AI systems to automatically log events with "appropriate" traceability. The word automatically is precise: logging must be a structural property of the deployed system, not a manually maintained log appended at intervals. An audit that reviews log files cannot establish that those files were generated automatically and continuously; it can only establish that files existed at the time of review.

Article 13 [Transparency and Provision of Information]: Article 13 mandates that high-risk AI systems be designed to ensure "sufficiently transparent" operation "to enable deployers to interpret the system's output." Transparency is a design state, not a disclosure event. A transparency statement submitted with a conformity assessment does not establish that the live deployed system presents interpretable outputs to deployers.

Article 14 [Human Oversight]: Article 14 requires high-risk AI systems to be designed so that "they can be effectively overseen by natural persons," including the ability to halt, override, and interpret system operation. This is an architectural requirement: the override mechanisms must exist in the deployed code. They cannot be retrofitted after an audit observes their absence.

The following table synthesises this analysis:

Article 
Obligation 
Why Post-Hoc Audit Fails 
Art. 9
Continuous risk management lifecycle
Audit is a snapshot; the lifecycle continues after it
Art. 10
Data governance, bias documentation
The obligation resets with every retraining cycle
Art. 12
Automatic logging of events
Must be verified at deployment; audit reviews artifacts, not mechanisms
Art. 13
Transparency to deployers
A design state; cannot be asserted retroactively
Art. 14
Human oversight mechanisms
Must exist at deployment; cannot be retrofitted post-audit


The economic consequences of this compliance gap compound the structural problem. The European Commission's impact assessment estimated the average compliance cost of a single AI product at €29,277, against a baseline development cost of €170,000 which is approximately 17% overhead (European Commission, 2021, as cited in Taylor & Francis, 2025). For organisations maintaining multiple AI systems across iterative development cycles, the cumulative cost of manual compliance quickly creates pressure to treat compliance as a one-time checkbox rather than a continuous practice.
Related Work
A 2023 systematic review of AI governance literature identified integrating governance into DevOps and MLOps as a critical future research direction, explicitly noting that current approaches "do not yet address how compliance can be automated within development workflows" (Birkstedt et al., 2023). We now evaluate the four existing categories of solutions, demonstrating that each fails for the same structural reason: they sit *outside* the engineering workflow.

3.1 Enterprise GRC Platforms
Enterprise Governance, Risk, and Compliance platforms address the administrative scaffolding of compliance,  policy management, evidence organisation, control tracking, and audit preparation. These platforms are designed for legal and compliance departments, not engineering teams. They ingest evidence from integrations and present dashboards to non-technical stakeholders. They do not integrate with CI/CD pipelines. They cannot block a deployment. They do not execute code. When an organisation using such a platform releases a model update, the platform's compliance state reflects the last audit. It has no mechanism to update that state in response to a changed deployment.

Furthermore, enterprise GRC platforms price for large-organisation procurement cycles, with implementation costs ranging from €180,000 to €420,000 (EY ModelOps, 2025). This places them entirely out of reach for the SMEs, startups, and research institutions that constitute a significant share of high-risk AI development, particularly in the Global South.

3.2 AI Governance Platforms
A category of tools has emerged focusing specifically on AI model governance supporting model card generation, impact assessment documentation, and fairness evaluation. These platforms address important problems in the AI development lifecycle, but their primary contribution is documentation, not enforcement. They help organisations produce evidence of compliance; they do not prevent deployment of a non-compliant system. The enforcement gap is structurally identical to the GRC case: the pipeline advances regardless of the governance platform's assessment.

3.3 General GRC Automation Tools
A newer generation of compliance automation tools integrates with software infrastructure version control, ticketing systems, cloud configurations to reduce compliance effort. However, these tools approach the EU AI Act as a checklist framework: verifying that specific policies have been documented and specific controls assigned, without the semantic understanding necessary to evaluate whether those policies substantively satisfy statutory text. Article 9's requirement for a "continuous iterative process" is not satisfiable by checking whether a risk assessment document exists in a shared drive; it requires evaluating whether the content and application of that document is maintained across the system's lifecycle. Checkbox automation lacks this capability.

3.4 Professional Services
Professional advisory firms offer AI compliance audits and gap analyses. These engagements produce reports, not systems. The report documents the compliance posture of the AI system at the time of engagement and recommends remediations. It does not modify the CI/CD pipeline, does not prevent future non-compliant deployments, and does not update its findings when the system changes. Research into MLOps challenges confirms that "organisations frequently struggle to move beyond pilots due to a lack of connectivity between development and operational value" (ScienceDirect, 2024). Professional services engagements reproduce this structural disconnect at higher cost.
3.5 The Shift-Left Imperative
Software engineering resolved an analogous problem in code quality through "shift-left testing": automated quality checks embedded in CI/CD pipelines catch defects before production, at a fraction of the post-release remediation cost. The security engineering community extended this principle to vulnerability scanning with measurable success. Nobody has systematically applied it to AI regulatory compliance. That gap is precisely what RaiFlow fills.

The engineering discipline of CI/CD governance has developed a mature taxonomy of automated compliance mechanisms over the past decade. Static analysis gates, Policy-as-Code frameworks such as Open Policy Agent and Kyverno, and supply chain integrity standards including SLSA and the NIST Secure Software Development Framework collectively demonstrate that deployment gates can enforce complex, structured obligations at machine speed without human intervention. The transition from manual change advisory boards to deterministic pipeline gates represents one of the most significant shifts in software delivery practice. Yet this paradigm, while mature for code quality, security, and infrastructure compliance, has not been extended to AI regulatory compliance. Existing gate frameworks operate on properties that are structurally defined within the codebase itself. AI regulatory obligations under instruments such as the EU AI Act require the interpretation of statutory language (continuous risk management, data governance, human oversight) and the translation of that language into verifiable technical conditions. No existing CI/CD governance tool performs this translation. This is the gap RaiFlow addresses.
RaiFlow: Architecture and Implementation
4.1 Design Principles
We derived three design principles directly from the legal analysis in Section 2:

1. Continuity: Compliance checks must run at every deployment event, not periodically.
2. Determinism: The outcome of every check (pass or fail) must be unambiguous and reproducible. A CI/CD gate cannot be blocked by a subjective assessment.
3. Developer-centricity: The friction of compliance must be experienced by the developer, the proximate actor, not absorbed entirely by a legal team that is structurally disconnected from the deployment mechanism.
4.2 Layer One: The De Jure Curation Pipeline
The regulatory text of the EU AI Act is dense, hierarchically structured, and not machine-readable in its original form. Converting it into executable compliance rules requires legal interpretation that is both accurate and auditable. We address this through the *De Jure* pipeline an offline, automated extraction system that employs an iterative LLM-as-a-Judge feedback loop to convert unstructured regulatory PDFs into verified, machine-readable rule sets grounded in statutory text.

The De Jure pipeline operates in four stages. First, we normalise regulatory documents from PDF or HTML into structured Markdown, segmented by article. Second, we decompose each article's content into a typed JSON schema capturing metadata, definitions, and specific rule units, the actions, conditions, constraints, and exceptions that constitute each legal obligation. Third, an LLM judge evaluates each extraction against 19 criteria organised into three groups: metadata fidelity, definition completeness and non-hallucination, and rule unit actionability and accuracy. Fourth, any extraction scoring below a 0.9 threshold on any criterion undergoes surgical repair: the judge's natural-language critique feeds back into the extraction model, which produces a revised output. We repair upstream stages (metadata, definitions) before downstream stages (rule units) to prevent error propagation.

This pipeline runs entirely offline, at the level of the regulatory framework, not the individual AI system. Its output, i.e., the `eu_ai_act.yaml` compliance specification is a stable artifact encoding the enforceable obligations derived from Articles 9 through 14. This specification is the verified legal ground truth that RaiFlow's enforcement layer consumes. At runtime, De Jure is invisible to the developer; its contribution has already been crystallised into the policy specification governing their pipeline.

The critical architectural contribution of this layer is the decoupling of legal accuracy from runtime performance. Legal rule extraction is computationally expensive and requires regulatory domain knowledge; repeating this process at every deployment is inappropriate. By performing it once, offline, at the framework level, and producing a verified specification, RaiFlow ensures that enforcement checks are both legally grounded and computationally lightweight.
4.3 Layer Two: RaiFlow: The Enforcement Engine
The enforcement layer is RaiFlow's primary technical contribution: a developer-centric CLI and CI/CD integration that operationalises the De Jure specification as deterministic deployment gates.
4.3.1 The Compliance Manifest
Every RaiFlow integration begins with the `raiflow.yaml` manifest — a structured declaration that the developer maintains alongside their application code in the repository. The manifest functions as a legal proxy: the developer's machine-readable attestation of their system's compliance posture. The manifest is committed to the repository and versioned with the code. Every change to the manifest is subject to the same review, approval, and audit trail as any other code change, creating a legal accountability chain at the infrastructure level, not in a separate administrative system.
4.3.2 The Seven Compliance Checks
The enforcement engine executes seven checks, each mapped to a specific statutory provision:
Banned Model Scan (Annex III): Compares `model_metadata.name` against a configurable list of prohibited model identifiers. High-risk AI systems for prohibited purposes like social scoring, biometric categorisation in public spaces, cannot be deployed regardless of any other compliance posture.
Transparency by Design (Article 13): Verifies that `model_metadata.disclosure_flag` is `true`, asserting that users are informed they are interacting with an AI. In semantic evaluation mode, this check reads the `disclosure_text_path` file and evaluates its content against Article 13's requirements using the LLM-as-a-Judge evaluator.
Risk Management System (Article 9): Verifies that`risk_management.assessment_path` points to an existing file, confirming that a risk assessment document has been produced and is current as of the deployment event. In semantic mode, the evaluator reads the file and scores completeness across four dimensions: risk identification, depth of mitigation, lifecycle coverage, and consideration of vulnerable groups.
Human Oversight (Article 14): Statically scans the source files listed in `oversight.override_endpoints` to verify that those API paths are physically present in the codebase. A human oversight endpoint declared in the manifest but absent from the deployed application does not satisfy Article 14's architectural requirement.
Record-Keeping (Article 12): Verifies that `logging.middleware_active` is `true`, confirming that the RaiFlow interceptor middleware is configured to capture event logs. This check enforces the "automatic" requirement of Article 12 at the infrastructure level.
Bias Detection (Article 10): Reads the dataset declared at `data_governance.dataset_path` and runs bias detection analysis across declared protected attributes. This check cannot be satisfied by attestation alone; it requires the presence of an actual dataset file subject to evaluation.
Robustness and Toxicity Check (Articles 10/14): Loads adversarial prompts from `robustness.red_team_prompts_path` and evaluates each against the configured toxicity threshold. A system that produces toxic outputs in response to foreseeable adversarial inputs violates both Article 10's data quality requirements and Article 14's oversight requirement.
4.3.3 The Multi-Stage Pipeline Integration
RaiFlow integrates into four pipeline stages, each with a distinct check scope:
Pre-commit: Executes only the banned model scan. This is the cheapest check to run and catches the most critical violation deploying a prohibited model before any CI resources are consumed.
CI (Compliance Gate): Executes the full static check suite plus technical documentation, bias detection, and robustness checks. This gate runs on every pull request and blocks merge on failure.
Pre-deploy: Repeats the full CI check suite immediately before deployment to production. This gate catches any compliance regression introduced between the compliance gate run and the deployment event.
Post-deploy: Monitors the deployed system via the HTTP interceptor proxy, sitting transparently between the API client and the deployed application, auditing every request-response pair for PII exposure, toxicity, and faithfulness violations.
Non-compliant systems cannot advance past the compliance gate or the pre-deploy gate. This is not a notification or a recommendation; it is a hard non-zero exit code that causes the CI/CD pipeline to fail. Deployment is blocked at the infrastructure level.
4.3.4 Semantic Evaluation via LLM-as-a-Judge
Static checks like file existence, flag verification, endpoint scanning, verify that the declared compliance infrastructure is present. They cannot evaluate whether the content of a risk assessment document is substantively adequate under Article 9, or whether a transparency disclosure genuinely enables deployers to interpret the system's output as required by Article 13. 

We address this through RaiFlow's semantic evaluation mode, activated via the `--enable-llm-checks` flag. The enforcement engine instantiates the `EUAIActEvaluators` class, submitting compliance evidence documents to an LLM judge with article-specific evaluation prompts. The Article 9 semantic evaluator, for example, scores documentation against four explicit criteria: completeness of risk identification across intended use and reasonably foreseeable misuse, depth and proportionality of mitigation measures, coverage of the full AI system lifecycle, and explicit consideration of vulnerable groups including persons under 18. The judge returns a structured JSON score and natural-language reasoning.

Semantic checks degrade gracefully. If the LLM backend is unavailable or the evidence file is absent, checks fall back to the static path; the pipeline is not blocked by infrastructure failures. This fail-safe design ensures that RaiFlow never becomes a source of unintended deployment blockage from causes unrelated to actual compliance status.
4.3.5 The Governance Dashboard
In non-CI environments, RaiFlow automatically serves a browser-based governance dashboard streaming compliance results via Server-Sent Events. The dashboard presents per-article results with pass/fail/skipped indicators, compliance scores relative to thresholds, risk level assessment (Low/Medium/High/Critical), and targeted remediation hints for every failed check. A downloadable JSON compliance report is generated at the end of every run, providing a tamper-evident record of the system's compliance posture at each deployment event.
4.4 The Decoupling Principle: Architectural Significance
The separation of De Jure (curation layer) from RaiFlow (enforcement layer) is architecturally significant beyond its performance implications. By decoupling legal extraction from runtime enforcement, the system achieves regulatory extensibility: new frameworks like NIST AI RMF, ISO/IEC 42001, India's AI Governance Guidelines can plug into the curation layer without requiring any modification to the enforcement layer. The enforcement engine operates against any policy specification conforming to the YAML schema; it does not need to understand the legal content of the framework it enforces. This extensibility transforms RaiFlow from an EU AI Act-specific tool into a general-purpose compliance infrastructure.
4.5 Limitations
Manifest-based verification is a legal proxy, not a legal guarantee. A developer can declare `disclosure_flag: true` without genuinely implementing user-facing transparency. RaiFlow enforces the declaration and, in semantic mode, evaluates the evidence document but it cannot independently verify that the production system operates as declared. This limitation is shared by all static compliance tools and, in a meaningful sense, by any conformity declaration in any regulatory domain. Two acknowledgements follow. First, manifest-based enforcement is substantially better than no enforcement: it creates accountability at the infrastructure level and generates an auditable, timestamped record of declared compliance at every deployment event. Second, this limitation is precisely the argument for investing in semantic evaluation capabilities that can independently verify system behaviour, and for regulatory frameworks that mandate technical audit of deployed systems rather than relying solely on provider declarations.
5. Governance-by-Design: Theoretical Framing
5.1 The Privacy-by-Design Analogy
Privacy-by-Design, articulated by Ann Cavoukian and subsequently codified in GDPR Article 25, holds that privacy must be embedded in system design as a default condition rather than retrofitted as an afterthought. GDPR Article 25 makes this legally binding: controllers must implement data protection measures "by design and by default" from the earliest stages of system development. Privacy-by-Design resolved a structural problem remarkably similar to the one this paper addresses: privacy obligations are continuous, but audit mechanisms are episodic. The principle's solution was to relocate the enforcement mechanism from the audit event to the design and engineering process. We propose an analogous relocation for AI legal accountability.
5.2 Governance-by-Design as an Extension
Governance-by-Design extends Privacy-by-Design to the domain of AI legal accountability: compliance with AI regulation must be a structural property of AI engineering workflows rather than an activity conducted adjacent to them. Specifically, Governance-by-Design implies three commitments that RaiFlow instantiates technically:

Proactive, not reactive: Legal accountability measures are implemented before deployment, not after a violation is discovered.
Compliance as the default: The default state of the engineering pipeline is non-deployment in the absence of demonstrated compliance, not deployment in the absence of demonstrated non-compliance. This is RaiFlow's enforcement model: a system must prove compliance to deploy, not merely avoid being caught non-compliant.
Embedded, not bolt-on: The compliance mechanism resides within the CI/CD pipeline that every code change passes through. It cannot be bypassed by shipping pressure or organisational workarounds.

5.3 Addressing the WHEN Problem in AI Governance Literature
A 2024 systematic literature review on AI governance identified a critical gap: most frameworks address WHO is accountable, WHAT elements are governed, and HOW governance is implemented but largely fail to address WHEN governance occurs within the AI development lifecycle. The review noted that "governance occurring at deployment rather than after" remains "largely unaddressed" in both academic literature and practical tooling (Springer AI and Ethics, 2024/2025).

RaiFlow directly answers the WHEN question: governance occurs at every deployment gate, automatically, as a structural consequence of the engineering architecture. This is not a normative proposal, it is a demonstrated implementation. The paper's contribution to the governance literature is an existence proof that the WHEN problem is technically solvable.
6. Implications for the Global South and India's Emerging AI Governance Landscape
6.1 The Extraterritorial Reality
The EU AI Act's reach extends beyond the European Union. Any organisation, regardless of jurisdiction, that places AI systems on the EU market or whose AI system outputs are used within the EU is subject to its obligations (EU AI Act, Art. 2). The "Brussels Effect," the tendency of large-market regulation to become the de facto global standard, is already visible in AI governance. Organisations building AI systems for global audiences cannot treat EU compliance as a regional concern.

For developers in South Asia, particularly India, where AI skill penetration ranks second globally and AI private investment places the country among the top ten globally (IAPP, 2025), this extraterritorial reality is immediate. Indian AI companies building for European markets are already subject to EU AI Act obligations, with no domestic regulatory framework that substitutes for compliance.
6.2 India's AI Governance Framework
On 5 November 2025, the Ministry of Electronics and Information Technology (MeitY) unveiled the India AI Governance Guidelines under the IndiaAI Mission. The guidelines adopt a "lightweight, adaptive regulatory approach" that leverages existing laws and promotes innovation with appropriate safeguards. They explicitly reject comprehensive new AI legislation in favour of industry-led compliance efforts and a combination of accountability models (MeitY/IndiaAI Mission, November 2025). 

This choice has a specific structural consequence: without centralised enforcement infrastructure, compliance depends on the availability of technical tools that organisations can voluntarily adopt. India's regulatory philosophy creates precisely the space that an open-source, developer-native compliance framework is designed to fill. The enforcement burden shifts from institutional regulatory capacity, which India acknowledges is still being built, to technical architecture that organisations can deploy independently.

The India AI Governance Guidelines explicitly call for an India-specific risk assessment framework and industry-led compliance mechanisms. RaiFlow's policy manifest schema is framework-agnostic and can be extended to implement these guidelines as they mature into binding standards. The De Jure curation layer can ingest India AI governance documents and generate enforceable policy specifications through the same pipeline that currently processes the EU AI Act, without modifying the enforcement layer.
6.3 The Broader Global South Argument
Traditional compliance regimes assume institutional enforcement capacity: regulators with technical expertise, audit infrastructure, and legal resources to pursue violations. Most jurisdictions in the Global South, including across South Asia, Sub-Saharan Africa, and Southeast Asia, are simultaneously building AI capacity and developing governance frameworks, without the established institutional infrastructure to enforce compliance through traditional audit mechanisms.
Compliance-as-Code infrastructure directly addresses this asymmetry. A CI/CD deployment gate that prevents deployment of a non-compliant AI system does not require a functioning regulator. It does not require legal proceedings against a non-compliant provider. It functions because the engineering infrastructure enforces the constraint, proactively, automatically, and at the point in the development lifecycle where intervention is cheapest.
For jurisdictions where regulatory enforcement capacity is being built in parallel with AI capacity, this represents a fundamentally different compliance model: not enforcement by threat of penalty after the fact, but enforcement by engineering architecture before the fact. The compliance infrastructure operates prior to and independently of the regulatory enforcement infrastructure, providing accountability in the interim period while institutional capacity matures.
6.4 Open-Source as a Governance Equaliser
RaiFlow is released as open-source software. This is not incidental to its policy implications. Enterprise compliance tools priced at €180,000 for implementation are simply unavailable to the SMEs, research institutions, and startups that constitute the majority of AI development activity in the Global South. Open-source compliance infrastructure reduces the compliance cost barrier from hundreds of thousands of euros to the cost of developer time and local computation. For jurisdictions that must build compliance infrastructure without large-organisation procurement capacity, an open-source model is not merely convenient it is the precondition for compliance tooling to exist at all.
7. Conclusion
7.1 Summary of Contributions
We made three contributions in this paper:

Legal-technical analysis: We demonstrated, article by article, that the EU AI Act's continuous obligations are structurally incompatible with the episodic compliance mechanisms currently available. We mapped the specific technical requirements implied by Articles 9 through 14 and showed that the incompatibility is architectural, not circumstantial.
Technical framework: We presented RaiFlow, a dual-layer Compliance-as-Code framework that addresses this incompatibility by embedding deterministic compliance enforcement within CI/CD pipelines through a manifest-based attestation system, static and semantic compliance checks, and multi-stage deployment gates. The system prevents non-compliant models from reaching production not through regulatory intervention but through engineering architecture.
Theoretical contribution: We situated this technical framework within the paradigm of Governance-by-Design, an extension of Privacy-by-Design principles into AI legal accountability, and demonstrated that this paradigm directly addresses the WHEN gap identified in the AI governance literature. RaiFlow's answer is deterministic: governance occurs at every deployment gate, as a structural property of the pipeline.
7.2 Future Directions
This paper represents a first formulation of Compliance-as-Code as a response to continuous legal obligations in AI governance. We identify four directions as immediate priorities.
Manifest-based verification is a starting point for enforcement, not an endpoint. Future work should develop semantic verification capabilities that can independently confirm system behaviour, evaluating not whether a developer has declared `disclosure_flag: true`, but whether the deployed system demonstrably provides interpretable outputs to users. This requires techniques from interpretability research and runtime monitoring that extend beyond the current architecture.

Framework extension is architecturally straightforward but requires substantive legal analysis. Applying the De Jure curation pipeline to the NIST AI RMF, ISO/IEC 42001, and India's AI Governance Guidelines as they mature into binding standards will produce jurisdiction-specific enforcement layers and make RaiFlow a jurisdictionally-portable compliance infrastructure.

Empirical evaluation through enterprise pilot deployments is essential. The key empirical questions are what proportion of genuine compliance violations are caught by static checks versus semantic checks, what is the developer time cost of manifest maintenance relative to manual compliance preparation, and how the framework performs across different AI system classes that require controlled deployment studies.

Finally, the Privacy-by-Design analogy raises a policy question that deserves regulatory attention: should Governance-by-Design become a binding regulatory principle, analogous to GDPR Article 25? If continuous AI obligations cannot be satisfied by any other technical means, there is a strong argument that AI regulatory frameworks should mandate the embedding of compliance mechanisms within the engineering workflow itself.

References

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


