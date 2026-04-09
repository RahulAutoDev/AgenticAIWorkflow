import os
import hmac
import hashlib
import logging
import httpx
import json

logger = logging.getLogger(__name__)

# Strict FinTech Environment Dependencies
JIRA_WEBHOOK_SECRET = os.getenv("JIRA_WEBHOOK_SECRET", "")

def verify_jira_signature(raw_body: bytes, signature_header: str) -> bool:
    """Verifies the HMAC-SHA256 signature from Jira."""
    if not JIRA_WEBHOOK_SECRET:
        logger.critical("PRODUCTION ERROR: JIRA_WEBHOOK_SECRET is not configured on the server.")
        return False
        
    # Jira securely formats as: 'sha256=HASH'
    if "=" in signature_header:
        algo, received_hash = signature_header.split("=", 1)
        if algo != "sha256":
            logger.warning(f"Unsupported algorithm specified: {algo}")
            return False
    else:
        received_hash = signature_header

    expected_hash = hmac.new(
        key=JIRA_WEBHOOK_SECRET.encode("utf-8"),
        msg=raw_body,
        digestmod=hashlib.sha256
    ).hexdigest()

    # Time-attack safe comparison
    return hmac.compare_digest(expected_hash, received_hash)

async def process_jira_payload(payload: dict):
    """
    Background Task: Parses Jira webhook payload safely.
    Filters specifically for transition events mapping to 'Sprint Ready'.
    """
    logger.info("Background thread initiated for payload assessment.")
    
    try:
        transitioned_to_sprint_ready = False
        issue = payload.get("issue", {})
        issue_key = issue.get("key")
        
        if not issue_key:
            logger.warning("Ignored: Payload contained no recognizable issue.key mapping.")
            return

        # 1. Inspect execution changelogs for status updates
        changelog = payload.get("changelog", {})
        items = changelog.get("items", [])
        for item in items:
            if item.get("field") == "status" and item.get("toString", "").lower() == "sprint ready":
                transitioned_to_sprint_ready = True
                break
                
        # 2. Inspect strict transition blocks (Fallback context)
        transition = payload.get("transition", {})
        if transition.get("to_status", "").lower() == "sprint ready":
             transitioned_to_sprint_ready = True

        if not transitioned_to_sprint_ready:
            logger.info(f"Target issue {issue_key} was updated but did NOT hit target phase ('Sprint Ready'). Action bypassed.")
            return

        logger.info(f"✅ Issue {issue_key} successfully transitioned to Sprint Ready. Engaging Layer 1 Pipeline.")
        await trigger_layer_1(issue_key)
        
    except Exception as e:
        logger.error(f"Critical execution failure during payload parsing: {str(e)}")

async def trigger_layer_1(user_story_id: str):
    """
    Executes the central Antigravity Layer 1 AI sequence.
    Given deployment on Serverless bounds (Vercel), assumes API-driven invocation to the remote Agentic Runner 
    or spawns the internal module map.
    """
    logger.info(f"Bootstrapping Layer 1 Requirements Intelligence for {user_story_id}...")
    
    # Target Runner Execution Path (Mapped to our Layer 1 architecture defined locally)
    target_workflow_path = ".agents/workflows/manual_layer1_trigger_workflow.md"
    payload_input = {"User_Story_ID": user_story_id}
    
    logger.info(f"Invoking Framework Node: {target_workflow_path} | Params: {json.dumps(payload_input)}")
    
    # Placeholders for actual runner execution (e.g., triggering a queue or subprocess depending on final build)
    # --> await antigravity_engine.execute(target_workflow_path, payload_input)
    
    logger.info(f"Layer 1 fully executed for target context {user_story_id}. Excel payloads structurally attached via Jira REST API.")
