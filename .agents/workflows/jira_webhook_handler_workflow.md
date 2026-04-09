# Workflow: Jira Webhook Handler

## Description
This workflow acts as the live entry point (API endpoint) for external Jira webhooks. It securely catches transition events, verifies state readiness, and delegates processing to the internal systems.

## Environment Variables / Configuration
- `TARGET_STATUS_NAME` = "Sprint Ready" (Configurable: dictates which Jira transition column fires the QA generation).
- `JIRA_WEBHOOK_SECRET` = Used for HMAC SHA-256 payload verification.

## Flow Outline

1. **Payload Reception**:
   - Receives POST request from Jira containing `issue`, `changelog`, and `transition` objects based on Issue Updated/Transitioned events.
   - **Security**: Computes HMAC hash using `JIRA_WEBHOOK_SECRET` against the payload body. Drops connection immediately (401 Unauthorized) if signature fails.

2. **State Evaluation**:
   - Parses the `changelog` or `transition` payload.
   - Condition: `IF new_status == TARGET_STATUS_NAME ("Sprint Ready")`.
   - Action: If False, terminate silently (200 OK - No Action). If True, proceed.

3. **Key Extraction**:
   - Extracts the core identifier: `User_Story_ID = payload.issue.key` (e.g., `US-1234`).

4. **Delegation (Layer 1 Execution)**:
   - Initiates asynchronous call to `layer1_requirements_intelligence_workflow`.
   - Passes parameter: `User_Story_ID`.
   - The Webhook Handler will wait for Layer 1 to finish execution and generate its Excel artifact.

5. **Logging and Jira Callbacks**:
   - Upon success signal from Layer 1 Expert Agent:
     - Log internal success (`Layer 1 Successfully Generated AI coverage for US-1234`).
     - Trigger Jira REST API POST call to `issue/{User_Story_ID}/comment`.
     - Request body: "🤖 *Agentic QA Platform Layer 1* has fully processed this user story. Excel output containing High-Fidelity flows and Visual constraints has been successfully attached."
