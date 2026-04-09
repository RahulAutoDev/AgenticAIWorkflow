# Layer 1: Requirements Intelligence - Deployment Guide

This document supplies the deployment standards for standing up the Jira Webhook Listener for Layer 1.

## Prerequisites
- A publicly accessible domain resolving to your API server running over fully secured HTTPS.
- Active authentication tokens for the Jira API (to fetch issue payload parameters, upload Excel attachments, and post automated comments).

## Environment Configuration
You must configure the following strict environment variables on your production server.

1. Generate a strong signature hash for webhook validation (e.g., using `openssl rand -hex 32`).
2. Add the parameters to your host `.env`:
```bash
JIRA_WEBHOOK_SECRET="your_long_secure_hash_string"
JIRA_API_TOKEN="your_jira_oauth_or_api_token"
JIRA_DOMAIN="your_org.atlassian.net"
```

## Bootstrapping the Webhook Listener

Depending on the underlying HTTP engine wrapped over the Antigravity framework, securely expose the `POST /webhook/jira` entrypoint.

Ensure traffic is properly proxied (e.g., via NGINX or AWS ALB) mapped to the internal listener port.

### Terminal Invocation
```bash
# Example using an antigravity deployment
antigravity-server start-listener --port 8080 --routes .agents/webhook/jira_webhook_receiver.md
```
*Layer 1 is now actively polling over the wire.*
