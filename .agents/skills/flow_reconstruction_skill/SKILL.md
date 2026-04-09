# Skill: Flow Reconstruction

## Description
Handles User Stories that only specify Acceptance Criteria without step-by-step guidance. Reconstructs realistic user journeys using context from previous specs or by querying the application via Playwright MCP.

## Input
- `Acceptance_Criteria` (array): List of ACs.
- `Project_Persona` (string): Project context.

## Output
- `Reconstructed_Flows` (array): Array of logical steps.
  - `Flow_ID` (string)
  - `Steps` (array of string actions)
  - `Fidelity_Score` (float): Confidence level in the reconstructed flow (0.0 to 1.0)

## System Prompt Context
"Given the Acceptance Criteria and Project Persona, infer the missing step-by-step user journey. If you need live DOM context, indicate a needed Playwright MCP action, otherwise generate the most likely standard FinTech flow (e.g., Login -> Dashboard -> Transfer -> OTP -> Success) fitting the AC."
