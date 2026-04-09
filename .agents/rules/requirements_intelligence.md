# Rule: Requirements Intelligence Core

## Description
Governs the foundational logic for extracting constraints, edge cases, and compliance needs from user stories.

## Principles
1. **Hybrid Grounding**: Combine the live context (Jira "Sprint Ready" User Stories) with foundational truth (`.agents/resources/project_persona.md`).
2. **Missing Steps Interpolation**: If a user story provides only Acceptance Criteria without explicit steps, use contextual understanding and previous application flow mappings to infer logical test steps.
3. **FinTech Compliance First**: Every requirement must be evaluated against potential regulatory impact. If a user story touches sensitive flows (e.g., payments, PII, auth), automatically elevate the risk level and demand explicit security/compliance test cases.
4. **Deterministic vs. Probabilistic**:
   - *Deterministic*: Strict adherence to provided Acceptance Criteria (Gherkin format).
   - *Probabilistic*: AI-generated edge cases, negative flows, and stress cases based on the FinTech context but not explicitly stated in the AC.

## Execution Trigger
- Triggered automatically by the `jira_enrichment_skill` when processing a new User Story.
