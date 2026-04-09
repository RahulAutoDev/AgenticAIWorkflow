# Testing Layer 1: Requirements Intelligence

This document provides explicit instructions on how to perform a manual test run of the Layer 1 FinTech QA processing pipeline bypassing standard Jira transition webhooks.

## Context

The `manual_layer1_trigger_workflow` allows you to fetch any live Jira User Story payload, execute Flow Reconstruction, run the adversarial Gatekeeper Validator loops, and generate the final highly-compliant Excel reports automatically.

## Instructions

1. Ensure the `.agents/resources/project_persona.md` is updated with your latest FinTech regulatory bounds (e.g., PSD2, GDPR, PCI-DSS rules).
2. Locate the Jira `User_Story_ID` you wish to test against (e.g., `US-1234`).
3. Open a terminal instance situated at the root of the project.
4. Run the Antigravity agentic runner specifying the workflow and the payload payload argument.

## Test Command Execution

Copy and paste the following snippet. Ensure you update the value `"US-1234"` to the exact ID you wish to process.

```bash
# Execute the Layer 1 Manual Trigger
antigravity-runner start .agents/workflows/manual_layer1_trigger_workflow.md --input '{"User_Story_ID": "US-1234"}'
```

*(Note: Depending on your specific runtime alias, `antigravity-runner` may alternatively map to `npm run agent` or `python main.py` in your active wrapper implementation)*

## Expected Pipeline Output

Upon successful completion of the full inference lifecycle (Enrichment → Generation → Validation → Export), the script will emit a console log similar to the following:

```
[Layer 1 Execution Complete]
---------------------------
Processing Output for: US-1234
Target Artifact Path : .agents/resources/US-1234_Test_Cases.xlsx
Flow Fidelity Score  : 0.95
Visual UIs Detected  : 1

Status: SUCCESS. Simulation of Jira webhook attachment complete.
```

If the execution fails, the validator will output the terminal error (e.g., missing API tokens or unreachable compliance boundaries), and a new `.agents/skills/` evolution skill document will be optionally drafted.
