# Skill: Artifact Export

## Description
This skill acts as the final irreversible serializer. It maps the multidimensional JSON arrays produced by test generation natively into an audit-ready `.xlsx` format.

## Absolute Constraints
The exporter is ULTRA-STRICT. If incoming JSON is missing any key mapped below, it must reject the payload and trigger a rollback. It must structurally generate exactly 5 sheets, with exact column headers.

### Sheet 1: `Test_Case_Summary`
1. `TC_ID`
2. `User_Story_ID`
3. `Risk_Level`
4. `Regulatory_Version`
5. `Flow_Fidelity_Score`
6. `Visual_Requirements_Detected`
7. `Execution_Type`
8. `Generated_Timestamp`
9. `Classification_Reason`

### Sheet 2: `Deterministic_Test_Cases`
1. `TC_ID`
2. `Scenario_Name`
3. `Given`
4. `When`
5. `Then`
6. `Expected_Result`
7. `Preconditions`
8. `Test_Data_Reference`
9. `Visual_Requirements`

### Sheet 3: `Probabilistic_Test_Cases`
1. `TC_ID`
2. `Scenario_Name`
3. `Edge_Type`
4. `Steps`
5. `Expected_Result`
6. `Risk_Reason`

### Sheet 4: `Traceability_Matrix`
1. `AC_ID`
2. `TC_ID`
3. `Regulatory_Rule_ID`
4. `Inferred_Steps`
5. `Coverage_Status`

### Sheet 5: `Validation_Metadata`
1. `TC_ID`
2. `Validator_Critique`
3. `Reflection_Iterations`
4. `Models_Used`
5. `Classification_Reason`
6. `New_Skill_Created`

## Final Target
Save locally to `.agents/resources/` or target the active Jira Webhook ID block.
