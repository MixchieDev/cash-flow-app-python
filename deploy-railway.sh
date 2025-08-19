#!/bin/bash

echo "🚀 Deploying Cash Flow App to Railway (Free Production)"

# Install Railway CLI if not exists
if ! command -v railway &> /dev/null; then
    echo "Installing Railway CLI..."
    npm install -g @railway/cli
fi

# Login to Railway
echo "Please login to Railway..."
railway login

# Deploy backend
echo "📊 Deploying Backend..."
cd backend
railway init --name cashflow-backend
railway add postgresql
railway up

# Get backend URL
BACKEND_URL=$(railway status --json | jq -r '.deployments[0].url')
echo "Backend deployed at: $BACKEND_URL"

# Deploy frontend
echo "🎨 Deploying Frontend..."
cd ../frontend
railway init --name cashflow-frontend
railway variables set VITE_API_URL=$BACKEND_URL
railway up

# Get frontend URL
FRONTEND_URL=$(railway status --json | jq -r '.deployments[0].url')

echo "✅ Deployment Complete!"
echo "🌐 Frontend: $FRONTEND_URL"
echo "🔗 Backend: $BACKEND_URL"
echo "📖 API Docs: $BACKEND_URL/docs"