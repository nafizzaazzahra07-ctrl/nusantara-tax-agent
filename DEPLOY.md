# Deploy guide

## What can run where
| Part | Where | Notes |
|---|---|---|
| Streamlit UI | **Streamlit Community Cloud** (free) | Needs a public GitHub repo |
| MCP server (for Wellknown / judges) | **Render / Railway / Fly.io** (Docker) | Streamable HTTP at `/mcp` |
| Vercel | not for Streamlit | Streamlit needs a long-running Python server with websockets; Vercel serverless can't host it. Use Vercel only if you later rebuild the UI in Next.js. |

## 1. Push to GitHub
```bash
git init && git add . && git commit -m "feat: Nusantara Tax Agent"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```
Check `git status` first: `.env` and `.streamlit/secrets.toml` must NOT be listed.

## 2. Streamlit Community Cloud
1. share.streamlit.io -> New app -> pick repo/branch `main`.
2. Main file path: `app/streamlit_app.py`. Python 3.12 (Advanced settings).
3. Secrets (Advanced settings -> Secrets):
```toml
GEMINI_API_KEY = "your-key"
TOOLBOX = "mcp"     # spawns the MCP server inside the app container; use "local" if it misbehaves
```
4. Deploy. Without a key the app still works (rules + human review).
Run history is stored on the container disk and is wiped on restart: say so in the demo, or export files.

## 3. MCP server on Render (Docker)
1. render.com -> New -> Web Service -> connect the repo -> Runtime: Docker.
2. No env needed (`PORT` is injected). Deploy. Endpoint: `https://<service>.onrender.com/mcp`.
3. Verify: `TOOLBOX=http MCP_URL=https://<service>.onrender.com/mcp streamlit run app/streamlit_app.py`
   then check the Activity log shows `mcp-http`.
4. Free instances sleep: open the URL ~1 minute before the demo.
