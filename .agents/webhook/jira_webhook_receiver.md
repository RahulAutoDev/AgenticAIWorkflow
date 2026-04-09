# Jira Webhook Receiver (Layer 1 API Endpoint)

This document defines the HTTP listener specification and pseudo-code architecture for integrating Layer 1 with Jira Cloud securely.

## Endpoint Definition
- **Method & Route**: `POST /webhook/jira`
- **Protocol**: HTTPS (Mandatory for Jira Cloud Webhooks)

## System Configuration
The hosting server MUST have the following environment variable running in its `.env` context:
- `JIRA_WEBHOOK_SECRET` = `<Your_Secure_Hash>`

## API Request Lifecycle

1. **Reception**: 
   A `POST` request arrives from Jira onto `/webhook/jira`.

2. **HMAC SHA-256 Validation**: 
   - Extract the `X-Hub-Signature` header from the incoming request.
   - Compute the HMAC SHA-256 hash using the raw request body string and the `JIRA_WEBHOOK_SECRET`.
   - Compare the computed hash with the provided header.
   - *If invalid*: Immediately return `401 Unauthorized` and drop the request.

3. **Status Check (Sprint Ready)**:
   - Parse the JSON request body.
   - Evaluate the `transition` or `changelog.items` array to verify if the issue status transitioned to explicitly `"Sprint Ready"`.
   - *If Failed/Not Sprint Ready*: Return `200 OK` safely dismissing the event to unblock Jira.

4. **Extraction & Background Asynchronous Hand-off**:
   - Extract the `issue.key` mapped as `User_Story_ID` (e.g., `US-1234`).
   - Spawn a background worker or non-blocking thread targeting the core sequence: `layer1_requirements_intelligence_workflow.md` passing the `User_Story_ID`.

5. **Immediate HTTP Return**:
   - To prevent Jira from interpreting a timeout error due to long-running generative tasks, return `200 OK` to Jira immediately.

6. **Execution & Jira REST Callback**:
   - The asynchronous worker executes the AI Flow validation, reconstruction, and artifact compilation native to Layer 1.
   - Upon completion, perform an authenticated REST call back to Jira (`POST /rest/api/3/issue/{User_Story_ID}/comment`) depositing the final approval:
     `"✅ Layer 1 has processed this User Story. Excel test cases attached."`
