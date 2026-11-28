# Proposed Title 1: From Statutory Text to Software Gates: A Dual-Layer Framework for Automated EU AI Act Compliance
# Proposed Title 2: RaiFlow: Scaling AI Governance via De Jure Rule Curation and Continuous CI/CD Enforcement
# Proposed Title 3: Operationalizing Algorithmic Accountability: Hierarchical Rule Extraction and Automated Compliance Gating for High-Risk AI

## Abstract
The rapid evolution of the Artificial Intelligence Act (Regulation (EU) 2024/1689) has introduced significant multi-stakeholder challenges in translating broad legal mandates into enforceable technical constraints. While traditional "point-in-time" audits fail to match the velocity of iterative MLOps lifecycles, traditional static analysis tools lack the semantic depth to interpret complex regulatory text. This paper presents a novel, dual-layer framework for AI governance that decouples regulatory **curation** from continuous **enforcement**.

The framework is comprised of two core systems:
1.  **De Jure (Curation Layer)**: An automated extraction pipeline that utilizes an iterative "LLM-as-a-Judge" feedback loop to convert unstructured regulatory PDFs into high-fidelity, machine-readable rule sets. By employing hierarchical "surgical" repairs, De Jure ensures that technical rules are grounded in verified legal definitions and metadata, achieving a 90%+ alignment with statutory text.
2.  **RaiFlow (Enforcement Layer)**: A lightweight, developer-centric tool that operationalizes curated rules as "Compliance Gates" within the CI/CD pipeline. RaiFlow enables deterministic auditing of system configurations, technical documentation, and human oversight endpoints, cryptographically blocking the deployment of non-compliant models.

This decoupling architecture allows for the high-computational rigor of legal extraction to occur offline, providing developers with low-latency, deterministic enforcement at runtime. We validate this approach through a case study on EU AI Act Articles 9–14, demonstrating that integrated "Compliance-as-Code" can scale AI governance without creating administrative bottlenecks. The research offers a blueprint for "Governance-by-Design," moving the focus of AI accountability from post-hoc litigation to proactive, systematic prevention.

---

## Paper Outline (Draft 3: "The Dual-Layer Architecture")

1. **Introduction: The Mechanical Divide in AI Law**
   - The "Extraction Problem" (Legal to Logic) vs. The "Enforcement Problem" (Logic to Live System).
   - Thesis: Separating curation from enforcement is the only way to scale AI governance in modern pipelines.

2. **Layer 1: The De Jure Curation Pipeline**
   - **Methodology**: LLM-as-a-Judge and Hierarchical Iterative Repair.
   - **Quality Benchmarking**: Why "Surgical Repair" beats zero-shot extraction for legal text.
   - **Output**: The creation of high-fidelity policy manifests (e.g., `eu_ai_act.yaml`).

3. **Layer 2: The RaiFlow Enforcement Engine**
   - **Architecture**: Decoupling complex extraction from lightweight runtime checks.
   - **DevSecOps Integration**: Pre-commit hooks, CI/CD gates, and automated pytest generation.
   - **Human-in-the-loop**: Incorporating Article 14 override endpoints and stakeholder dashboards.

4. **Technical Evaluation: Bridging the Gap**
   - Testing the framework against real-world High-Risk AI scenarios.
   - Accuracy of the De Jure extracted rules vs. manually annotated gold-standards.
   - Latency and developer friction benchmarks for RaiFlow gates.

5. **Legal & Policy Implications for South Asian Governance**
   - Leveraging open-source curation to lower the "Compliance Barrier" for emerging digital economies.
   - Platform accountability and the shift towards cryptographic proof of compliance.

6. **Conclusion**
   - Summary of the Dual-Layer contribution.
   - Future work: Expanding to the NIST AI RMF and multi-jurisdictional mapping.
