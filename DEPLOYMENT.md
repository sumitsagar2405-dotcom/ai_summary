# Deploying `ai_summary` (Render + Vercel)

## 1. Backend on Render
1. Push this `ai_summary` folder to a GitHub repository (keep `app/.env` out of git; `.gitignore` already excludes `.env`).
2. In Render, create a **New Web Service** (or use **Blueprint** to auto-detect `render.yaml`):
   - **Root Directory**: leave blank (repo root)
   - **Build Command**: `pip install -r app/requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. Add **Environment Variables** in Render:
   - `MONGODB_URI` — your MongoDB Atlas connection string
   - `GEMINI_API_KEY` — your Google Gemini API key
   - `CORS_ORIGINS` — `*` (or your Vercel URL, e.g. `https://your-app.vercel.app`)
4. Deploy and copy your Render URL (e.g. `https://ai-summary-backend.onrender.com`).

## 2. Frontend on Vercel
1. In Vercel, import the same repository:
   - **Root Directory**: `frontend`
   - **Framework Preset**: `Vite`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
2. Add **Environment Variable** in Vercel:
   - `VITE_API_BASE_URL` = `https://your-backend-service.onrender.com` (no trailing slash needed)
3. Deploy. `frontend/vercel.json` handles React Router SPA routes so refreshing any page works without 404 errors.
