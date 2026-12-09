# nusantara-tax-agent
# nusantara-tax-agent

## Struktur Proyek
- `mcp_server/` — Server MCP khusus logika pajak & parser (`server.py`, `tax_rules.py`)
- `agent/` — Orkestrator Gemini + Sandcovery runner (`orchestrator.py`)
- `app/` — UI (Streamlit atau Next.js)
- `sample_data/` — Dataset CSV simulasi mutasi rekening