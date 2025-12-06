# IdeaForge Deployment Guide

## Quick Deploy to Vercel + Railway (5 minutes)

### 1. Push to GitHub
```bash
cd "c:/Users/BANU/OneDrive/Desktop/BANU/My Projects/mini/nosu.io"
git init
git add .
git commit -m "Initial commit: IdeaForge"
git branch -M main
# Create repo on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/ideaforge.git
git push -u origin main
```

### 2. Deploy Backend to Railway
1. Go to https://railway.app and sign in
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your IdeaForge repository
4. Add PostgreSQL: Click "New" → "Database" → "PostgreSQL"
5. Add Redis: Click "New" → "Database" → "Redis"
6. Configure backend service:
   - Root directory: `backend`
   - Add environment variables:
     ```
     DATABASE_URL=${{Postgres.DATABASE_URL}}
     REDIS_URL=${{Redis.REDIS_URL}}
     JWT_SECRET_KEY=your-super-secret-key-here
     GEMINI_API_KEY=AIzaSyBu0gLaYh8iY1yzNa6RpNskRa8Nat3fBdY
     CORS_ORIGINS=https://your-app.vercel.app
     ENVIRONMENT=production
     DEBUG=False
     ```
7. Deploy! Railway will auto-build and start your backend
8. Copy your Railway backend URL (e.g., `https://ideaforge-backend.railway.app`)

### 3. Deploy Frontend to Vercel
1. Go to https://vercel.com and sign in
2. Click "Add New" → "Project"
3. Import your GitHub repository
4. Configure:
   - Framework: Other
   - Root Directory: `./`
   - Build Command: (leave empty)
   - Output Directory: `./`
5. Update `vercel.json` with your Railway backend URL
6. Deploy!

### 4. Update Configuration
1. Update `vercel.json` line 5 with your Railway backend URL
2. Update Railway environment variable `CORS_ORIGINS` with your Vercel URL
3. Redeploy both services

### 5. Test Your Deployment
Visit your Vercel URL and test:
- ✅ Registration
- ✅ Login
- ✅ Idea generation
- ✅ Rating
- ✅ Critique

---

## Alternative: Local Docker Deployment

If you have Docker installed and want to run everything locally:

```bash
# Make sure Docker Desktop is running
docker-compose up -d

# Access at http://localhost
```

---

## Troubleshooting

**Backend won't start on Railway:**
- Check logs in Railway dashboard
- Verify all environment variables are set
- Ensure `requirements.txt` is in backend folder

**Frontend can't connect to backend:**
- Update `vercel.json` with correct Railway URL
- Update CORS_ORIGINS in Railway to include Vercel URL
- Check Railway backend is running

**Database errors:**
- Railway auto-provisions PostgreSQL
- DATABASE_URL is automatically set
- Check Railway logs for connection errors

---

## Cost
- **Vercel**: Free tier (100GB bandwidth/month)
- **Railway**: $5 free credit/month (usually enough for small apps)
- **Total**: ~$0-5/month for hobby projects

---

## Next Steps
1. Set up custom domain on Vercel
2. Monitor usage in Railway dashboard
3. Set up error tracking (Sentry)
4. Add analytics
5. Configure email notifications

For detailed deployment options, see `deployment_plan.md` artifact.
