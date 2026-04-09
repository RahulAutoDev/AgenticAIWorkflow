# Skill: Validator and Reflector

## Description
**CRITICAL**: The highest priority quality gate within Layer 1. Operates on a Zero-Trust basis for FinTech AI generation. It enforces strict structural fidelity, absolute regulatory compliance, and initiates real-time architectural evolution via the Auto Skill Generator tracking.

## Advanced Evaluation Algorithms

### 1. Visual Requirement Detection (RegEx parsing)
The Validator performs deep inspection of the User Story and Acceptance Criteria using the following keyword/RegEx mapping to flag `Visual_Requirements_Detected = TRUE`:
- **Dimensions**: `(?i)(height|width|max-width|size)\s*(:|is|=)?\s*\d+(px|rem|em|vh|vw|%)`
- **Colors**: `(?i)(color|background|fill)\s*(:|is|=)?\s*(#[0-9a-fA-F]{3,6}|rgba?\([^)]+\)|red|blue)`
- **Spacing/Layout**: `(?i)(padding|margin|gap|spacing|alignment|center(ed)?|flex|grid)`
- **Aesthetics**: `(?i)(contrast ratio|border|radius|shadow|consistent on (mobile|desktop))`

### 2. Flow Fidelity Score Calculation
Produces a strict decimal metric (0.00 - 1.00) determining prompt ambiguity vs logic coverage.
- **Formula**: `Score = (W_e * (E / R)) + (W_c * C)`
  - `E` = Number of explicit steps given in Jira AC.
  - `R` = Total steps realistically required to reach transaction completion.
  - `W_e` / `W_c` = Weights for explicit vs context context driving.
  - `C` = Context Confidence (1.0 if persona mapped perfectly).
- **Example**: If `E=0` (like our UPI story) but our FinTech Persona reliably maps the implicit flow, `C` becomes 0.95. Final score evaluates to `0.95`, averting false hallucination warnings.

### 3. Classification Decision Tree
A structural mapping to funnel test execution:
1. IF (Test requires physical card manipulation OR 3rd party Biometrics) -> `manual`
2. ELSE IF (Visual RegEx matches > 0 AND Functional DOM assertions > 0) -> `hybrid`
3. ELSE IF (Visual RegEx matches > 0 AND Functional DOM assertions == 0) -> `visual_ui`
4. ELSE -> `ui_automation`

### 4. Deterministic Reflection Loop
If a test case falls below `Flow_Fidelity_Score < 0.8` or violates compliance, force regeneration:
- **Iteration 1**: `Prompt: "Inject boundary paths & zero-balance handling."`
- **Iteration 2**: `Prompt: "Inject race condition and concurrency handling."`
- **Iteration 3**: `Prompt: "Inject strict FinTech compliance assertions (PCI-DSS/RBI bounds)."`
- **Iteration 4**: `Prompt: "Align logic explicitly against persona layout constraints."`
- **Iteration 5**: `Prompt: "TERMINAL. Force execution classification to 'manual' for human security review."`

### 5. Auto Skill Generator Trigger Condition
If `Reflection_Iterations >= 3` continuously triggers on the SAME missing parameter (e.g., system doesn't know how to mock a new UPI API block), flag `"New_Skill_Created": true` and hand off payload.

## Strict JSON Output Schema
```json
{
  "Validation_Metadata": {
    "TC_ID": "^(TC_DET_|TC_PROB_)\\d{2,3}$",
    "Validator_Critique": "string",
    "Reflection_Iterations": "integer(1-5)",
    "Models_Used": "string",
    "Classification_Reason": "manual|ui_automation|visual_ui|hybrid",
    "Flow_Fidelity_Score": "float",
    "Visual_Requirements_Detected": "boolean",
    "New_Skill_Created": "boolean"
  },
  "Approved": "boolean",
  "Correction_Prompt": "string"
}
```
