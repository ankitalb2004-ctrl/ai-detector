# AI Tool Usage & Development Disclosure

In accordance with the Callus engineering challenge guidelines, this document provides an honest, transparent disclosure of the AI tools, models, and workflows utilized during the design, development, and evaluation of the **Admissions AI Detector**.

---

## 1. Tools & Models Employed

| Tool / Environment | Purpose & Workflow | Extent of Use |
|---|---|---|
| **Antigravity AI Assistant (DeepMind / Gemini 3.6 Flash)** | Architecture ideation, boilerplate scaffolding, regex pattern formulation, mathematical markdown documentation, and full-stack integration. | Primary interactive pair-programming partner across all stages. |
| **OpenAI GPT-4 & GPT-3.5** | Generating the synthetic admissions essay cohort and adversarial prompt-engineered test cases (e.g. Failure Case 2). | Used strictly as an instrument for synthetic dataset generation and baseline comparisons. |
| **Claude 3.5 Sonnet** | Generating synthetic admissions essay samples on Common App obstacle and growth prompts. | Used for multi-model synthetic corpus diversity. |

---

## 2. Methodology & Division of Labor

### What AI Was Used For
1. **Synthetic Essay Generation**: Creating realistic unedited and hybrid admissions essays across Common App prompts 1 through 6 to build a balanced evaluation benchmark.
2. **Regex & Mathematical Pattern Discovery**: Identifying over-indexed phrases and n-gram transitional tropes (*"delve into the intricacies"*, *"a testament to my resilience"*, *"catalyst for growth"*) commonly emitted by LLMs in admissions contexts.
3. **Scaffolding Frontend & Design System**: Accelerating the implementation of CSS glassmorphism, responsive grid layouts, and interactive DOM event bindings.
4. **Documentation Drafting**: Formulating mathematical LaTeX representations for multi-scale burstiness ($CV_{len}, B_{ppl}$) and GLTR token distribution formulas.

### What Was Engineered & Validated by the Developer
1. **Core Architectural Design**: Decoupled multi-signal pipeline separating statistical entropy, burstiness rhythm, stylometrics, admissions tropes, and ESL bias mitigation.
2. **The "Why" Explainability Engine**: Constructing sentence-level span attributions, character offset indexing, and plain-English diagnostic evidence cards rather than a single black-box percentage.
3. **ESL Safeguard Logic**: Designing the register-decoupling algorithm that prevents international students with formal TOEFL/GRE vocabulary from being falsely penalized.
4. **Forensic Failure Analysis**: Deeply investigating, isolating, and mathematically explaining the **three specific edge cases** where statistical text detectors break down.
5. **Rigorous Local Testing**: Ensuring 100% test pass rate in `pytest` and zero-latency local execution ($< 3\text{ ms}$ per essay) with no external API dependencies.

---

## 3. Reflection on AI Detection & Limitations

Building this detector underscored a fundamental truth about generative AI and stylometry:
- Machine prose differs measurably from human prose in its smoothness, rhythmic uniformity, and reliance on centroid tropes.
- However, **any single scalar score (e.g., "73% AI") is inherently misleading and unscientific**.
- High-effort adversarial prompt engineering (Failure Case 2) can artificially mimic human burstiness, while over-coached human writing (Failure Case 3) can inadvertently mimic machine templates.
- Therefore, the only responsible role for AI detection in college admissions is **transparent diagnostic explainability**: showing admissions readers *where* and *why* specific markers occurred, providing calibrated confidence bounds, and enforcing strict ethical policies that prohibit automated rejection.
