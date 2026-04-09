# Agentic QA Platform v2.2

This is the repository for the Agentic QA Platform driving Requirements Intelligence natively connected to Jira Cloud.

## FinTech Target Architecture
Layer 1 strictly relies on a robust hierarchy of deterministic agents driven by FinTech boundary conditions (PCI-DSS, RBI limits).

## 🔥 Security & Deployment Warning 🔥
1. **Never commit your `.env` file to version control (e.g., GitHub).**
2. **Always ensure `.env` is listed inside your `.gitignore`.** 
3. **Use strong randomly generated cryptographically secure secrets for `JIRA_WEBHOOK_SECRET`** to prevent external payload spoofing into the Gatekeeper architecture.

For Vercel deployment, rely strictly on edge-injected Environment Settings panel. See `.agents/README_DEPLOYMENT.md` for full context.
