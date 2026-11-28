# De Jure: Iterative LLM Self-Refinement for Structured Extraction of Regulatory Rules

## Executive Summary
**De Jure** (Document Extraction with Judge-Refined Evaluation) is a fully automated, domain-agnostic pipeline for converting dense, hierarchically structured regulatory text into machine-readable JSON rules. It eliminates the need for human annotation or domain-specific prompting by utilizing an iterative "LLM-as-a-Judge" feedback loop to refine extractions.

---

## 🛠️ The De Jure Pipeline
The pipeline operates in four sequential stages:

1.  **Normalization & Pre-processing**: Converts raw source documents (PDF/HTML) into structured Markdown using tools like `Docling`. It segments text by section delimiters and indexes them for traceability.
2.  **Semantic Decomposition (Rule Generation)**: Extracts rules into a typed JSON schema. Unlike flatter models, it decomposes rules into metadata, definitions, and specific rule units (actions, conditions, constraints, exceptions).
3.  **Multi-Criteria Judgment**: An "LLM Judge" evaluates the extraction across **19 dimensions** organized into three groups:
    *   **Stage 1: Metadata (6 criteria)**: Citation accuracy, date precision, etc.
    *   **Stage 2: Definitions (5 criteria)**: Completeness and non-hallucination of terms.
    *   **Stage 3: Rule Units (8 criteria)**: Actionability, neutrality, and classification accuracy.
4.  **Hierarchical Iterative Repair**: If a stage scores below a 90% threshold, the system re-prompts the LLM with the judge's natural-language critique to perform "surgical" repairs. Upstream components (metadata/definitions) are repaired *before* rule units to prevent error propagation.

---

## 📈 Key Findings & Results
*   **Monotonic Improvement**: Extraction quality increases consistently with each iteration, reaching peak performance within 3 attempts.
*   **Cross-Domain Generalization**: Achieved **94%+ average scores** across disparate domains (SEC finance, HIPAA healthcare, and the EU AI Act) without modifying prompts or schemas.
*   **Model Competitiveness**: High-capability open-source models (like Qwen3-VL) paired with iterative repair approached the performance of proprietary models (GPT-5-mini).
*   **Downstream Utility**: In RAG-based compliance QA, answers grounded in De Jure rules were preferred **73.8% to 84.0%** of the time over previous state-of-the-art flatter representations.

---

## 💡 Technical Significance
The paper proves that **explicit, interpretable evaluation criteria** can substitute for human annotation in complex legal domains. It highlights **hierarchical repair** as the dominant factor in extraction quality—ensuring the "foundation" (definitions/metadata) is solid before building the complex rule logic.
