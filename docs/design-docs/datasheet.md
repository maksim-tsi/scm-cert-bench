# Datasheet for SCM-Cert-Bench

## Motivation

**Purpose**: The SCM-Cert-Bench was created to evaluate the robustness and capability of agentic AI systems in supply chain management, particularly their ability to handle complex, tool-augmented reasoning tasks.

**Creators**: Maksim Ilin and Dmitry Pavlyuk

**Funding**: [To be added]

## Composition

**Instances**: The dataset consists of 150 question-answer pairs derived from professional SCM competencies (ASCM CPIM certification).

**Instance Representation**: Each instance is a JSON object containing:
- `question_id`: Unique identifier (e.g., "QMCO-001")
- `question_text`: The question posed to the agent
- `cognitive_template`: The template category (QMCO, QOPT, QANA, etc.)
- `grounding_facts`: Array of relevant knowledge base facts
- `ground_truth_answer`: The correct answer
- `ground_truth_reasoning`: Step-by-step reasoning process

**Data Split**: 
- Main benchmark: 150 questions (Hybrid variant)
- Adversarial variants: Distractor and Contradiction versions for robustness testing

**Missing Data**: N/A - All instances are complete

**Confidentiality**: The dataset does not contain confidential or sensitive information. All logistics data is either synthetic or publicly available.

## Collection Process

**Data Acquisition**: Questions are programmatically generated from Cognitive Task Templates (CTTs) derived from the ASCM CPIM body of knowledge.

**Sampling Strategy**: Questions cover diverse SCM competencies with stratified sampling across cognitive templates.

**Data Collection**: 
- Static knowledge: Extracted from textbooks and certification materials
- Live knowledge: Web-scraped data on global logistics infrastructure (ports, routes)

**Time Frame**: Dataset generated in 2025

**Ethical Review**: Not applicable (synthetic educational dataset)

## Preprocessing/Cleaning/Labeling

**Preprocessing**: 
1. CTT definitions created from ASCM CPIM standards
2. Knowledge base constructed from textbook facts and web data
3. Questions generated via template instantiation
4. SHACL validation applied for schema compliance

**Raw Data**: Not retained (questions are synthetically generated)

**Labeling**: Ground truth answers and reasoning steps are generated algorithmically based on the knowledge base and template logic.

## Uses

**Primary Use**: Evaluate agentic AI systems on SCM tasks requiring tool usage and robust reasoning.

**Appropriate Uses**:
- Benchmarking AI agents in supply chain contexts
- Testing robustness to adversarial inputs
- Academic research on agentic AI capabilities

**Inappropriate Uses**:
- Real-world logistics decision-making (dataset is for evaluation only)
- Training models (small dataset size)

**Impact on Future Uses**: This benchmark establishes evaluation standards for agentic AI in high-stakes domains.

## Distribution

**Distribution**: Available via GitHub repository under MIT License

**Copyright**: MIT License - free to use with attribution

**Restrictions**: Must cite the accompanying paper when used in research

## Maintenance

**Maintainer**: Maksim Ilin (maksim-tsi)

**Update Schedule**: Major versions released annually; minor updates for bug fixes as needed

**Versioning**: Semantic versioning (v1.0, v1.1, v2.0, etc.)

**Contact**: [To be added - GitHub issues or email]

## Limitations

- Dataset size: 150 questions (plus adversarial variants)
- Domain-specific: Focused on SCM/logistics
- Language: English only
- Geographic bias: European logistics infrastructure emphasized
- Temporal: Live knowledge base requires periodic updates
- Synthetic: Questions are generated, not from real-world scenarios

## References

Ilin, M., & Pavlyuk, D. (2025). *The SCM-Cert-Bench: A Hybrid, Standards-Based Benchmark for Evaluating the Robustness and Capability of Agentic AI in Logistics*. [Conference Proceedings to be added].

---

*This datasheet follows the framework proposed by Gebru et al. (2021) in "Datasheets for Datasets".*
