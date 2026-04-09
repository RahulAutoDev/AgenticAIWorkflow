# Workflow: Layer 1 - Requirements Intelligence

## Input Interface
- **Required Argument**: `User_Story_ID` (string) - Passed directly by either the live `jira_webhook_handler_workflow` or the testing `manual_layer1_trigger_workflow`.

## Flow Outline

1. **Ingestion**:
   - Agent: Orchestrator
   - Skill: `jira_enrichment_skill`
   - Action: Queries Jira for the specific `User_Story_ID` provided as input and standardizes the payload into internal JSON.
   
2. **Flow Interpolation**:
   - Skill: `flow_reconstruction_skill`
   - Action: Computes missing steps yielding `Reconstructed_Flows` and `Flow_Fidelity_Score`.
   
3. **Test Generation**:
   - Skill: `test_case_generation_skill`
   - Context: Analyzes against `.agents/resources/project_persona.md`, `visual_test_detection` rules, and FinTech constraints.
   - Action: Generates Gherkin (Deterministic) and Edge Cases (Probabilistic).
   
4. **Classification**:
   - Skill: `test_classification_skill`
   - Action: Tags cases as `manual | ui_automation | visual_ui | hybrid`.
   
5. **Validation & Loop**:
   - Agent: Validator / Reflector
   - Skill: `validator_reflector_skill`
   - Action: Critiques generation. If rejected, feeds `Correction_Prompt` back to Step 3. Limit to 5 Reflection Iterations.
   - Condition: If a recurring blindspot is found, trigger `auto_skill_generator`.
   
6. **Export & Closure**:
   - Skill: `artifact_export_skill`
   - Action: Writes the 5-sheet native Excel document and returns success signal to the invoking handler.
