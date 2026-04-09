# Vercel Deployment Instructions (Layer 1 Listener)

This document maps out the specific steps to safely deploy the Layer 1 FinTech Webhook listener serverlessly onto Vercel infrastructure.

## Configuration Requirements

Your Layer 1 API structure has been configured structurally inside `/app` and natively relies on `FastAPI` and serverless `.json` properties natively understood by the Vercel architecture.

### Deployment Steps:

**1. Install Vercel CLI (Optional but recommended):**
```bash
npm i -g vercel
```

**2. Local Verification (Optional Testing):**
Before pushing to edge networks, verify constraints locally:
```bash
# Export your secure hash constraint
export JIRA_WEBHOOK_SECRET="local_dev_hash"

# Run Uvicorn listener
uvicorn app.main:app --reload --port 8000
```

**3. Direct Vercel Push:**
Ensure your terminal is located at the root of your project folder (where `vercel.json` exists).
```bash
# Push directly to Vercel
vercel
```
Follow the prompt commands. When queried for the project root, approve the default directory mapping.

**4. Set Production Environment Variables:**
Vercel requires the FinTech security parameters injected explicitly into your edge deployment settings.

- Navigate to your **Vercel Dashboard**.
- Select your newly created Project > **Settings** > **Environment Variables**.
- Add the required strict variables:
  - Key: `JIRA_WEBHOOK_SECRET` | Value: `your_actual_production_jira_hash`
- **SAVE** and trigger a Production Redeploy.

**5. Update Jira Settings:**
Take the permanent App URL provided to you by Vercel after a successful deployment, and paste it into Jira mapping the explicit route:
*e.g. `https://your-app-domain.vercel.app/webhook/jira`*
