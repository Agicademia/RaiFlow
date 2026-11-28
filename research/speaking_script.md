# RaiFlow Presentation Script: 5-Minute Pitch

**Target Venue:** South Asian Technology Law Conclave 2026
**Presentation Time:** 5 Minutes (Approx. 650 words)

---

### **Slide 1: Title Slide (0:00 - 0:25)**
*“Good morning/afternoon. My name is Vaibhav Satish, and today I’m presenting RaiFlow. We are addressing a fundamental crisis in AI governance: the fact that while AI systems evolve in hours, our legal compliance mechanisms still move in weeks. RaiFlow is a 'Compliance-as-Code' framework designed to bridge that gap by moving enforcement directly into the engineering pipeline.”*

### **Slide 2: The Problem (0:25 - 0:50)**
*“The problem is a temporal one. We have engineering velocity on one side and legal accountability on the other. Currently, compliance is episodic—a snapshot audit that is outdated the moment a model is retrained. This 'Temporal Gap' makes legal obligations structurally unenforceable in high-velocity environments. If you can’t enforce it at the speed of code, you can’t enforce it at all.”*

### **Slide 3: EU AI Act Obligations (0:50 - 1:15)**
*“The EU AI Act, particularly Articles 9 through 14, mandates 'continuous' and 'automatic' obligations. Risk management isn't a one-time document; it's a lifecycle. Human oversight isn't a policy; it's an architectural feature. Our analysis shows that traditional post-hoc audits fail these articles because they review artifacts of the past rather than mechanisms of the present.”*

### **Slide 4: Why Current Solutions Fail (1:15 - 1:40)**
*“Why can’t we just use existing tools? Because Enterprise GRC platforms are built for lawyers, not developers. AI governance tools focus on documentation, not enforcement. And general policy engines like OPA lack the semantic intelligence to understand what 'Human Oversight' actually looks like in code. This leaves us with an 'Accountability Gap' that results in high overhead and low compliance.”*

### **Slide 5: The Solution: RaiFlow (1:40 - 2:05)**
*“RaiFlow solves this through a Dual-Layer Architecture. We decouple the **Curation** of law from the **Enforcement** of law. This means lawyers and LLMs handle the legal complexity offline, while engineers get a simple, deterministic command-line tool that blocks non-compliant deployments automatically. We call this paradigm: **Governance-by-Design**.”*

### **Slide 6: Layer 1: De Jure Pipeline (2:05 - 2:35)**
*“Layer 1 is the 'De Jure' pipeline. It uses an LLM-as-a-Judge feedback loop to extract machine-readable rules from dense regulatory PDFs. It reaches over 84% preference in extraction fidelity. Crucially, this runs offline. It produces a verified policy specification—a 'Ground Truth'—that the rest of the system consumes without needing to re-read the law at runtime.”*

### **Slide 7: Layer 2: RaiFlow Enforcement (2:35 - 3:05)**
*“Layer 2 is the Enforcement Engine. Developers maintain a simple `raiflow.yaml` manifest—a legal proxy committed alongside their code. RaiFlow then integrates into CI/CD gates. If a model fails a check, the build fails. The deployment is blocked at the infrastructure level. Compliance is no longer a recommendation; it is a structural constraint of the pipeline.”*

### **Slide 8: The Seven Checks (3:05 - 3:35)**
*“We enforce seven specific checks: from scanning for banned models under Annex III to verifying human oversight endpoints in the source code. We combine static checks—like 'does this file exist?'—with semantic LLM checks—like 'does this risk assessment actually address vulnerable groups?' This ensures compliance is substantive, not just a checkbox.”*

### **Slide 10: PrivateGPT Results (4:00 - 4:25)**
*“The results were telling. PrivateGPT passed transparency and logging checks but **failed** Article 9 and 14. Why? Because the repo genuinely lacked risk documentation and override endpoints. RaiFlow provided actionable remediation hints to fix these. It proved we can detect genuine legal gaps with high specificity while the system is still in development.”*

### **Slide 11: Global South & India (4:25 - 4:50)**
*“Finally, the policy implications. For the Global South, especially India, we face a 'Compliance Asymmetry.' We have high international obligations but limited institutional capacity. RaiFlow empowers organisations to self-regulate using open-source architecture. Our framework is ready to ingest the November 2025 India AI Guidelines as they evolve into binding standards.”*

### **Slide 12: Conclusion (4:50 - 5:00)**
*“In conclusion, RaiFlow moves governance from the courtroom to the compiler. By addressing the 'WHEN' gap in AI governance, we make accountability a default property of the machine. Thank you. You can find the tool at `pip install raiflow`.”*
