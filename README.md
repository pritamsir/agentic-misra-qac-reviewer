# Agentic MISRA C Review Assistant (QA·C + LLM)

## Overview
This project demonstrates how **Agentic AI** can be safely applied to
**automotive static code analysis** by orchestrating **QA·C** with a
Large Language Model (LLM).

The agent does **not replace static analysis**.
It acts as a **review assistant** that explains MISRA C violations
and suggests corrective actions.

---

## Architecture
QAC Static Analysis
|
Violation Parser (Tool Agent)
|
MISRA Explanation Agent (LLM)
|
Safety-Oriented Review Report


---

## Why Agentic AI?
Static analysis tools produce large volumes of warnings.
This system improves productivity by:
- Preserving deterministic compliance checks
- Adding human-readable explanations
- Supporting ISO 26262 workflows

---

## Functional Safety Principles
- No auto-fix or auto-approval
- QA·C remains source of truth
- LLM used only for explanation
- Suitable for safety-critical development

---

## How to Run
```bash
python demo.py
Disclaimer

QA·C is a proprietary tool by PRQA/Perforce.
This repository does not redistribute QA·C.

Author

Pritam Sirpotdar
Senior ADAS / System Engineer
Agentic AI & Automotive Validation
