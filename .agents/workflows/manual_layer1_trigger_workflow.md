# Workflow: Manual Layer 1 Trigger

## Description
This workflow provides a manual override and testing mechanism for Layer 1. Instead of waiting for a Jira Webhook transition event, developers or QA architects can trigger the full pipeline against any specific Jira User Story.

## Input Interface
- **Required Argument**: `User_Story_ID` (string) - The explicitly targeted Jira ID (e.g., `"US-1234"`).

## Flow Outline

1. **Jira REST API Fetch (Initial Poll)**:
   - Queries the Jira REST API explicitly for the provided `User_Story_ID`.
   - Bypasses any "Sprint Ready" status checks and forces ingestion regardless of column state.
   - Parses the JSON response body.

2. **Delegation (Layer 1 Execution)**:
   - Initiates a synchronous block call to the `layer1_requirements_intelligence_workflow`.
   - Passes parameter: `User_Story_ID`.
   - Waits for Layer 1 to finish executing the Flow Reconstruction, Test Generation, Classification, Gatekeeper validation, and Artifact Export cycles.

3. **Logging and Jira Callbacks**:
   - Upon success signal from the Artifact Exporter and Orchestrator:
     - Output success to local terminal/execution log.
     - Trigger Jira REST API POST call to `issue/{User_Story_ID}/comment`.
     - Request body: "Layer 1 executed successfully via Manual Trigger. Excel attached."
