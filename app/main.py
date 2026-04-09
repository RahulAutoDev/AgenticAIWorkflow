import logging
from fastapi import FastAPI, Header, HTTPException, Request, BackgroundTasks
from app.webhook_handler import verify_jira_signature, process_jira_payload

# FinTech Production Grade Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title="Jira Webhook Receiver", description="FinTech Layer 1 QA Webhook Endpoint")

@app.post("/webhook/jira")
async def jira_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    x_hub_signature: str = Header(None)
):
    """
    Secure Jira Webhook Entrypoint.
    Executes HMAC signature validation before offloading the payload parsing to a background task,
    ensuring a non-blocking 200 OK response is instantly returned to Jira to prevent timeout penalties.
    """
    if not x_hub_signature:
        logger.warning("Rejected: Missing X-Hub-Signature header")
        raise HTTPException(status_code=401, detail="Unauthorized: Missing signature")

    # Read raw body necessary for precise HMAC-SHA256 mathematical comparison
    raw_body = await request.body()
    
    # High-Security Cryptographic Secret Verification
    if not verify_jira_signature(raw_body, x_hub_signature):
        logger.error("Rejected: HMAC Signature mismatch. Potential payload tampering.")
        raise HTTPException(status_code=401, detail="Unauthorized: Invalid signature")

    # Safe payload parsing
    try:
        payload = await request.json()
    except Exception as e:
        logger.error(f"Failed to parse incoming JSON payload: {str(e)}")
        raise HTTPException(status_code=400, detail="Bad Request: Invalid JSON")

    # Delegate FinTech constraints parsing and Layer 1 QA generation to the async stack
    background_tasks.add_task(process_jira_payload, payload)
    
    logger.info("Webhook received securely. Offloading to background parser.")
    return {"status": "success", "message": "Payload verified. Async pipeline initiated."}
