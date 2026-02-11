# Expense Tracker API - Deployment Guide

## Summary

 **Created**: Complete FastAPI backend with expense tracking features
 **Location**: `/home/rahmanayon/expense-tracker-backend/` in Cloud Shell
 **GitHub Repo**: https://github.com/rahmanayon/expense-tracker-api

## Files Created

- `main.py` - FastAPI application with all endpoints
- `requirements.txt` - Python dependencies
- `Dockerfile` - Container configuration for Cloud Run
- `.dockerignore` - Build optimization
- `README.md` - API documentation

## API Endpoints

### Core Features
- `POST /api/expenses` - Add expense/income
- `GET /api/expenses` - List all (with filters)
- `GET /api/summary` - Financial summary
- `GET /api/categories` - Available categories

## Next Steps to Deploy

### 1. Push Code to GitHub (You need to do this)

You'll need a GitHub Personal Access Token:
1. Go to https://github.com/settings/tokens
2. Generate new token (classic)
3. Select scopes: `repo`
4. Copy the token

Then in Cloud Shell:
```bash
cd ~/expense-tracker-backend
git push -u origin main
# When prompted:
# Username: rahmanayon
# Password: [paste your token]
```

### 2. Enable Billing on Google Cloud

**REQUIRED**: Your project needs billing enabled to deploy to Cloud Run.

1. Go to: https://console.cloud.google.com/billing
2. Link a billing account to project `gen-lang-client-0333328848`
3. Note: Cloud Run free tier includes:
   - 2 million requests/month
   - 360,000 GB-seconds memory
   - 180,000 vCPU-seconds

### 3. Deploy to Cloud Run

Once billing is enabled, run in Cloud Shell:
```bash
cd ~/expense-tracker-backend

# Deploy to Cloud Run
gcloud run deploy expense-tracker-api \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --platform managed

# This will:
# - Build your Docker container
# - Deploy to Cloud Run
# - Give you a public URL
```

### 4. Get Your API URL

After deployment completes:
```bash
gcloud run services describe expense-tracker-api \
  --region us-central1 \
  --format 'value(status.url)'
```

Save this URL - you'll use it on your Android device!

## Using on Android Mobile

### Option 1: Mobile Browser
Open your mobile browser and navigate to:
- `https://YOUR-API-URL/` - API info
- `https://YOUR-API-URL/docs` - Interactive API docs (Swagger UI)

### Option 2: Build Android App
The Android app needs to be built separately with Android Studio using the code from Genspark.

## Testing the API

### Add an Expense (using curl on mobile or desktop):
```bash
curl -X POST "https://YOUR-API-URL/api/expenses" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 50.00,
    "category": "Groceries",
    "description": "Weekly shopping",
    "date": "2024-12-02",
    "type": "expense"
  }'
```

### Get Summary:
```bash
curl "https://YOUR-API-URL/api/summary"
```

### Access from Mobile Browser:
Simply open: `https://YOUR-API-URL/docs`

This gives you an interactive API interface where you can:
- Add expenses
- View all expenses
- Get summaries
- Test all endpoints

## Cost Estimate

With Cloud Run's pay-per-use model:
- **Free tier**: 2M requests/month
- **Beyond free tier**: ~$0.40 per million requests
- **Typical personal use**: $0-5/month

## Troubleshooting

### "Billing not enabled"
- Enable billing at: https://console.cloud.google.com/billing
- Link billing account to your project

### "Permission denied" on git push
- Use Personal Access Token instead of password
- Get token from: https://github.com/settings/tokens

### API not accessible
- Check Cloud Run service is deployed
- Verify `--allow-unauthenticated` flag was used
- Check the service URL is correct

## Features Included

 Expense and income tracking
 Category management
 Date range filtering
 Budget tracking
 Financial summaries
 CORS enabled for mobile access
 RESTful API design
 Auto-generated documentation (Swagger/OpenAPI)

## What's Next?

1. **Deploy the API** (follow steps above)
2. **Test on mobile browser** using the API docs
3. **Build Android app** (optional) using Android Studio with Genspark code
4. **Add features**: Database (Cloud SQL), authentication, notifications

## Support

- API Documentation: Visit `https://YOUR-API-URL/docs`
- GitHub Issues: https://github.com/rahmanayon/expense-tracker-api/issues
- Google Cloud Docs: https://cloud.google.com/run/docs
