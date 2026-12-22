# Deployment Instructions (v0.39.2)

Canonical version: see `VERSION.md` (currently `0.39.2` (synced 2026-12-22)). Never hardcode the version in app logic; `dashboard.py:get_version()` reads it at runtime.

1. **Prerequisites:** Python 3.12 (project uses a local `.venv` via `uv`); Windows, Linux, or Docker host.
2. **Install:** `uv pip install -r requirements.txt` (includes `tweepy[async]`, `Flask`, `openai`, `Pillow`, `python-dotenv`).
3. **Configure:** Copy `.env.example` to `.env` and fill X API + OpenAI credentials there. Placeholders in the repo are `YOUR_*` only; real secrets live in the vault, never in repo files.
4. **Verify (needs working shell):** `python -m unittest test_bot.py`, `flake8 .`, `python bot.py --dry-run`.
5. **Run:**
   - Dashboard: `python dashboard.py` (default port 5000; QA uses 5001/5002 to avoid collisions).
   - Bot loop: `python bot.py` (or `python bot.py --dry-run` for no Twitter writes).
   - Or: `./start.sh` (dashboard + bot).
6. **Deploy:** GitHub Actions CI on `main` builds and pushes to GHCR (see `.github/workflows/ci.yml`). No live deployment record is kept in this repo; confirm with Robert before pointing any server at a live X account.
