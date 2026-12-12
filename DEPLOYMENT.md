# Deploy the learning platform

The Next.js application runs on Vercel. A single Python container serves Advisor, Faculty, Course Generator, Project Generator, Project Evaluator, Research Helper and Library. Browser uploads go directly to the Python origin. The separate admin dashboard and placement service are outside this deployment.

## 1. Prepare the repository

Commit the deployment files and application changes to the private repository used for deployment. Include the newly tracked files under `frontend/lib`, `backend/faculty/faculty_config.py` and `backend/ai research helper/research_model.py`. Keep local environment files and Clerk's temporary keys out of Git.

In Vercel, import the repository and set **Root Directory** to **frontend**. Choose **Next.js** and **Node.js 22.x**. The project uses `npm ci` and `npm run build`. Pick the production domain and use its exact HTTPS origin below. [Vercel monorepo setup](https://vercel.com/docs/monorepos)

## 2. Deploy the Python API

The included Render blueprint uses a **paid Standard instance and a 1 GB persistent disk**. Review the cost before applying it. Alternatively, deploy the Dockerfile on a container host with a persistent volume mounted at `/data`. Keep a single replica because Advisor stores its document cache in memory.

In Render, create a Blueprint from the repository's `render.yaml`. Enter these variables in the hosting dashboard.

| Variable | Value |
| --- | --- |
| FRONTEND_ORIGINS | Comma-separated allowed HTTPS origins including the production Vercel URL and any preview URLs you want to test |
| GEMINI_API_KEY | Gemini key for generation, evaluation, research and quizzes |
| OPENROUTER_API_KEY | OpenRouter key for Advisor and Faculty |
| SCRAPINGDOG_API_KEY | ScrapingDog key with credits for video and Scholar results |
| DOCUMENT_SIGNING_KEY | Render generates this value. On other hosts set a stable, random secret of at least 32 bytes. |

The first image build downloads the Faculty models. Verify `https://<api-host>/health` returns a healthy status. The server uses `PORT` or 8080. Faculty document links expire after 24 hours. The database retains the documents. Restarting the container clears Advisor's in-memory document cache.

The gateway allows browser requests from the configured origins. Its AI endpoints are publicly reachable. Configure access controls and usage limits on the API host before sharing it broadly.

## 3. Configure Vercel

Set the names in `frontend/env.example` in **Settings → Environment Variables** for each target environment.

| Variable | Value |
| --- | --- |
| NEXT_PUBLIC_AI_GATEWAY_URL | HTTPS API origin without a path, e.g. `https://example.onrender.com` |
| NEXT_PUBLIC_APP_URL | Exact Vercel frontend origin |
| NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY, CLERK_SECRET_KEY | Matching keys from the Clerk instance configured for the frontend domain |
| NEXT_PUBLIC_SUPABASE_URL, NEXT_PUBLIC_SUPABASE_ANON_KEY, SUPABASE_SERVICE_ROLE_KEY | Values from the existing Supabase project containing the profile, community and collaboration tables |
| OPENROUTER_API_KEY | Server-side skill extraction on project completion |
| NEXT_PUBLIC_JOB_SEARCH_URL | Optional full URL for an external job search endpoint. This repository has no matching job search handler. |

Keep secrets in server-side variables. Configure Clerk's production domain and redirect settings. Use the existing Supabase database with its row-level policies enabled. The repository's collaboration SQL alone does not provision the complete application database.

## 4. Build and verify

Deploy from Vercel after setting the variables. Redeploy after changing any public variable because Next.js embeds those values at build time. For a linked CLI project, run these commands in PowerShell.

```powershell
Set-Location frontend
npx vercel login
npx vercel link
npx vercel --prod
```

Open the deployed site, sign in, load the profile and test each learning tool with sample content. Check the browser's Network panel for HTTPS requests to the API host. A blocked preflight usually means the exact browser origin needs adding to `FRONTEND_ORIGINS`.
