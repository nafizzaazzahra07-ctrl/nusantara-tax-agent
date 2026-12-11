# Prompt to hand to an AI coding agent (Claude Code / Cursor / Codex) for deployment

Copy everything inside the box.

```
You are my DevOps pair. Repo: Nusantara Tax Agent (Python, Streamlit UI + FastMCP server). Read README.md and DEPLOY.md first.

Goal: get a public Streamlit demo and a public MCP server running, WITHOUT committing secrets.

Do, in order, and stop to ask me when a step needs my login or a secret:
1. Run `pip install -r requirements-dev.txt && pytest -q`. All tests must pass. If something fails, fix the cause, do not delete tests.
2. Run `git status`. Make sure .env, runs/ and .streamlit/secrets.toml are ignored. Create the GitHub repo (use `gh` if installed, else tell me the exact commands) and push to main.
3. Streamlit Community Cloud: tell me the exact fields to fill (repo, branch main, main file app/streamlit_app.py, Python 3.12) and the Secrets TOML I must paste. Never print my API key.
4. MCP server: deploy the Dockerfile to Render (or Railway/Fly.io if I prefer). Confirm that https://<host>/mcp answers MCP requests by running:
   TOOLBOX=http MCP_URL=https://<host>/mcp python -c "from agent.toolbox import get_toolbox; print(get_toolbox().call('get_ptkp', {'status':'TK/0'}))"
5. Smoke test the live Streamlit app: pick sample `freelancer_clean.csv`, Run agent, and confirm Gross = Rp280.000.000 and NPPN tax = Rp6.900.000 with the manual norma 50% option.
6. Report: the two public URLs, what you changed, and anything still manual (Wellknown registration, Sandcovery SDK).

Rules: do not weaken the tax engine tests, do not hardcode keys, do not invent tax numbers, keep the disclaimer "Estimate only, not tax advice".
```

Do NOT deploy to Vercel: Streamlit does not run on Vercel serverless.
