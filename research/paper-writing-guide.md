Section 2 — The EU AI Act: Legal Obligations and the Engineering Gap (900 words)
The argument: Explain the EU AI Act's risk architecture, the specific obligations of Articles 9–14, and why they are structurally impossible to meet using existing compliance approaches.
Key facts to use:

Across the surveyed literature on EU AI Act compliance, persistent gaps emerge in enforceability, proportionality, and auditability, compounded by fragmented accountability along the value chain. People Managing People
The European Commission's own impact assessment estimated the average compliance cost of a single AI product at €29,277, against a baseline mean development cost of €170,000. github
Article 9 requires a risk management system to be understood as a continuous iterative process planned and run throughout the entire lifecycle of a high-risk AI system, requiring regular systematic review and updating. ZoomInfo

The key legal argument for this section: The word "continuous" in Article 9 is the pivotal word. Post-hoc audits by definition cannot satisfy a continuous obligation. This is the legal argument that makes RaiFlow necessary, not just useful. Make this argument explicitly.
Map each article to what it technically requires:
ArticleObligationWhy it breaks post-hoc auditArt. 9Continuous risk management lifecycleAudit is point-in-timeArt. 10Data governance, bias documentationChanges with every retrainingArt. 12Automatic logging of eventsMust be verified at deployment, not afterArt. 13Transparency to deployersMust be declared before deploymentArt. 14Human oversight mechanismsMust exist at deployment, not be retrofitted

Section 3 — The Compliance Gap: Why Existing Solutions Fail (700 words)
The argument: Map the four categories of existing solutions and demonstrate that each fails for the same structural reason — they sit outside the engineering workflow.
Key citation: A 2023 systematic review of AI governance literature identified incorporating AI governance into AI system development and operations, specifically DevOps and MLOps, as a critical future research direction — acknowledging that current governance approaches do not yet address how compliance can be automated within development workflows. Augment Code
The four failure modes (write one paragraph each):

Enterprise GRC platforms (OneTrust, IBM watsonx.governance) — built for legal departments, priced out of reach for SMEs, no CI/CD integration
AI governance platforms (Credo AI, Holistic AI) — model card and impact assessment tools, policy-first not pipeline-first, produce documentation not enforcement
General GRC automation (Sprinto, Drata) — treat EU AI Act as a checkbox framework, lack semantic understanding of statutory obligations
Professional services (Big Four) — produce reports not systems; organisations frequently struggle to move beyond pilots due to a lack of connectivity between development and operational value and the challenges of deploying effective real-time monitoring Drata

Close with the shift-left argument: software engineering solved the equivalent problem for code quality through automated testing embedded in CI/CD pipelines. Nobody has applied this to AI regulatory compliance. That gap is what RaiFlow fills.

Section 4 — RaiFlow: Architecture and Implementation (1,200 words)
The argument: Describe the dual-layer architecture in enough technical and legal detail to demonstrate that it genuinely maps to statutory obligations, not just checkbox compliance.
Sub-section 4.1 — De Jure: The Curation Layer
Explain that De Jure, developed in prior research, is an offline pipeline that employs an LLM-as-a-Judge iterative feedback loop to convert unstructured regulatory PDFs into machine-readable rule sets grounded in statutory text. Emphasise: it runs entirely offline, produces a compliance specification, and is invisible at runtime. This is the correct attribution approach — prior research, building block, not your primary contribution.
Sub-section 4.2 — RaiFlow: The Enforcement Layer
This is your primary contribution. Walk through the architecture:
Manifest declaration: Developer declares raiflow.yaml — system name, risk classification, model metadata, oversight endpoints, logging configuration, data governance paths, robustness config. This manifest is the legal proxy — the developer's attestation of their system's compliance posture.
Seven compliance checks and their statutory basis (be specific):

Article 9: Verifies risk_management.assessment_path file exists — continuous risk documentation
Article 10: Runs bias detection on declared dataset, checks data governance fields — data governance
Article 12: Verifies logging.middleware_active: true — record-keeping
Article 13: Verifies model_metadata.disclosure_flag: true — transparency
Article 14: Verifies human oversight endpoints declared — human oversight
Banned model scan — risk classification enforcement
Robustness/toxicity check on red-team prompts — accuracy and robustness

CI/CD integration: Four pipeline stages — pre-commit, compliance gate, build-and-sign, deploy gate. Non-compliant systems cannot deploy. Cryptographically signed audit report generated.
Dashboard: Live SSE streaming dashboard with per-article results, overall score, risk level (Low/Medium/High/Critical), remediation hints, downloadable report.
Sub-section 4.3 — The Decoupling Principle
This is architecturally significant and worth a dedicated sub-section. The separation of curation from enforcement means: legal extraction (computationally expensive, requires regulatory expertise) happens once, offline, at framework level. Enforcement (lightweight, deterministic, developer-facing) happens continuously at pipeline level. This decoupling allows the system to scale — new regulatory frameworks plug into the curation layer without changing the enforcement layer.
Sub-section 4.4 — Limitations (be honest — this builds credibility)
Manifest-based verification is a legal proxy, not a legal guarantee. A developer can declare disclosure_flag: true in the manifest without having genuinely implemented transparency. RaiFlow enforces the declaration, not the underlying reality. This is a known limitation shared by all static compliance tools. Acknowledge it, then argue that this is still significantly better than no enforcement at all — it creates accountability at the infrastructure level and generates an audit trail.

Section 5 — Governance-by-Design: Theoretical Framing (700 words)
The argument: Situate RaiFlow within a theoretical framework — Governance-by-Design — and argue why this paradigm represents a necessary evolution in AI accountability.
Draw an analogy to Privacy-by-Design (Article 25 GDPR), which is now a legally recognised principle: privacy must be embedded in system design rather than retrofitted. Governance-by-Design extends this: legal accountability must be embedded in the engineering workflow rather than applied through external audit.
Key citation: A 2024 systematic literature review on AI governance identified a critical need for frameworks that address WHO is accountable for AI systems, WHAT elements are being governed, WHEN governance occurs within the AI development lifecycle, and HOW it is implemented through tools and policies — noting that the WHEN question, specifically governance occurring at deployment rather than after, remains largely unaddressed. Sprinto
Argue that RaiFlow answers the WHEN question: governance occurs at every deployment gate, continuously, automatically. This is the contribution to the theoretical literature.

Section 6 — Implications for the Global South and India's Emerging AI Governance Landscape (800 words)
The argument: The compliance-as-code paradigm is not only relevant for the EU — it is particularly relevant for jurisdictions in the Global South that are simultaneously building AI capacity and developing governance frameworks, without the institutional infrastructure to enforce compliance through traditional means.
India-specific content (use these facts):
India ranks second globally in AI skill penetration and is among the top ten countries in AI private investment, while simultaneously lacking standalone AI legislation — with existing IP, data protection, and cybersecurity regulations being adapted to apply to AI. Europa
On November 5, 2025, MeitY officially unveiled the India AI Governance Guidelines under the IndiaAI Mission — advocating a lightweight, adaptive regulatory approach that leverages existing laws and promotes innovation with appropriate safeguards rather than imposing new AI-specific legislation. EU Artificial Intelligence Act
India's AI governance framework proposes an India-specific risk assessment framework, industry-led compliance efforts, and a combination of accountability models to mitigate risks — explicitly calling for compliance infrastructure that can operate within existing regulatory regimes.
The RaiFlow-India argument: India's "lightweight, industry-led" approach to AI governance creates a specific need for compliance tooling that does not depend on regulatory enforcement infrastructure. RaiFlow's architecture is relevant here in two ways. First, Indian AI companies building for European markets are already subject to EU AI Act obligations — RaiFlow addresses this immediately. Second, RaiFlow's extensible architecture can incorporate India's emerging risk classification framework as the guidelines mature into binding standards. The De Jure curation layer can ingest the India AI Governance Guidelines PDF and generate enforceable rules from them through the same pipeline that processes the EU AI Act.
The broader Global South argument: Traditional compliance regimes assume institutional enforcement capacity — regulators with technical expertise, audit infrastructure, legal resources to pursue violations. Most jurisdictions in the Global South do not have this capacity in the short to medium term. Compliance-as-code infrastructure shifts the enforcement burden from institutional capacity to technical architecture. A deployment gate does not require a regulator to function. This makes it a particularly appropriate model for jurisdictions where regulatory enforcement is still being built.

Section 7 — Conclusion (400 words)
Three paragraphs:
First: restate the problem and the contribution. AI regulation is binding law. The tools to meet it have not kept pace. RaiFlow demonstrates that compliance can be a structural property of AI engineering workflows rather than a retrospective check.
Second: the theoretical contribution. Governance-by-Design as a paradigm — extending Privacy-by-Design into the domain of AI legal accountability — offers a framework that aligns with how AI systems are actually built and deployed.
Third: future directions. Manifest-based verification is a starting point. Future work includes semantic verification of declared compliance posture, extension to NIST AI RMF and ISO/IEC 42001 frameworks, adaptation to India's AI governance framework as it matures, and empirical evaluation through enterprise pilot deployments.

References (use these — all sourced and verified)

EU AI Act — Regulation (EU) 2024/1689 of the European Parliament and of the Council, Official Journal, 12 July 2024
Birkstedt, T., Minkkinen, M., Tandon, A., Mäntymäki, M. (2023). AI governance: themes, knowledge gaps and future agendas. Internet Research, 33(7), 133–167
Systematic literature review on AI governance — Springer AI and Ethics (2024/2025)
EY ModelOps frameworks (2025) — bridging AI governance and value
MLOps challenges — ScienceDirect (2024)
Gaps in AI-Compliant Governance Frameworks — MDPI (2025) — the "compliance asymmetry" paper
Navigating the AI regulatory landscape — Taylor & Francis (2025) — contains the €29,277 compliance cost figure
India AI Governance Guidelines — MeitY/IndiaAI Mission, November 5, 2025
IAPP Global AI Governance Law and Policy: India
NIST AI Risk Management Framework 1.0 (2023)


Three Things to Remember While Writing
Write for lawyers, not engineers. Explain every technical concept with a legal analogy. "CI/CD pipeline" should always be followed by "the automated workflow that governs every code change before it reaches production." Do not assume technical literacy.
Be honest about limitations. A law conference audience will ask hard questions. Acknowledging that manifest-based verification is a proxy for compliance, not a guarantee, makes the paper more credible, not less.
The India section is your biggest differentiator. Every other paper at this conference about EU AI Act will be EU-focused. The India angle — especially citing the November 2025 MeitY guidelines — is genuinely fresh and relevant to this specific audience. Do not shortchange that section.