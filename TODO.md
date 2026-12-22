# Immediate TODOs

- [x] Consolidate dashboard UI into an intuitive single-page layout.
- [x] Wire all backend controls to the UI (sandbox test generation, runtime target updating, live logs, graceful shutdown).
- [x] Add informative tooltip markers to every major UI metric and control.
- [x] Implement desktop system tray icon runner (`tray.py`) with server management and dashboard launcher.
- [x] Implement visual meme/infographic card generation (`meme_generator.py`) and UI preview.
- [x] Add automated test coverage and verification for dashboard endpoints, meme generator, and system tray.
- [x] Verify visual rendering using Playwright end-to-end testing.
- [x] Add dark/light UI theme switcher in dashboard settings with persistence and API support.
- [x] Add multi-persona humor profiles (`tactful_engineer`, `witty_ai`, `deadpan_astronomer`) with live selector in dashboard.
- [x] Add community joke rating and approval tracking system (+1/-1 votes, approval rate metric card, `/api/ratings`).
- [x] Implement autonomous scheduled tweet queue (`scheduler.py`, `scheduled_tweets` table, `/api/schedule`, and queue management UI).
- [x] Add weekly calendar visual view and queue metrics breakdown for scheduled tweets (`/api/schedule`, `#calendar-grid`, `#queue-metrics-badge`).
- [x] Implement automated weekly performance digest engine and exportable markdown report (`digest.py`, `/api/digest`, and Command Center digest card).
- [x] Implement automated digest webhook dispatcher supporting Discord, Slack, and generic JSON endpoints (`webhook.py`, `/api/webhook`, and UI alert triggers).
- [x] Extract and document historical Tweepy script draft and foundational concepts from commit history into `docs/HISTORICAL_EXTRACTS.md`.
- [x] Implement automated recurring background digest webhook worker (`check_and_dispatch_recurring_digest`) in polling loop and dashboard controls.
- [x] Implement dedicated CLI report generator (`generate_digest.py`) and direct attachment download endpoint (`/api/digest/download`).
- [x] Implement multi-window delta trend comparisons and operational health scorecard in `digest.py` and Command Center UI.
- [x] Implement multi-platform federation syndication engine (`syndication.py`, Mastodon ActivityPub & Bluesky ATProto).
- [x] Add social federation management UI, live status badges, and test broadcast trigger in Command Center UI.
- [x] Implement cross-platform federation engagement polling for Mastodon & Bluesky (`syndication.py`, `db.py`, `/api/syndication/poll`, `/api/syndication/metrics`, and UI reach stats).
- [x] Implement automated performance digest standalone HTML export with styled cards and badges (`digest.py`, `/api/digest/download?format=html`, Command Center button).
- [x] Implement automated performance threshold alerts evaluating system anomalies across database, queue backlog, and humor ratings (`digest.py`, `webhook.py`, UI badge).
- [x] Refine CLI digest generator (`generate_digest.py`) to support `--format html` and `--format all` outputs.
- [x] Implement defensive error resilience and validation in dashboard digest attachment delivery (`/api/digest/download`).
- [x] Implement top-performing reply extraction and highlighting across HTML/MD digests and webhooks (`digest.py`, `webhook.py`).
- [x] Embed anomaly alert callouts and healthy status indicators directly into digest reports (`digest.py`).
- [x] Wire top reply stats and persona badges into the Command Center Performance Digest card (`templates/index.html`).
- [x] Implement CLI flags `--prefix`, `--quiet`, `--json-indent`, and process exit codes in `generate_digest.py`.
- [x] Add per-platform engagement rates (average likes/shares per post) in digest reports (`digest.py`).
- [x] Bound and sanitize `days` parameter (1-365) and filename prefixes in `/api/digest/download` (`dashboard.py`).
- [x] Add unit test coverage for CLI pipeline flags, formats, and bounded downloads (`test_bot.py`).

- [x] Implement automated thread splitting and chunking for long-form cross-platform posts (`splitter.py`, `syndication.py`, `/api/split-preview`, Command Center Thread Preview UI).
- [x] Implement Peak Hour Auto-Scheduler recommendation engine targeting high-engagement industry windows (`scheduler.py`).
- [x] Expose `/api/schedule/optimal-slot` REST API with audience reasoning.
- [x] Wire "Suggest Peak Slot" button and dynamic suggestion banner into Command Center UI (`templates/index.html`).
- [x] Add automated unit tests for peak hour scheduling and API integration (`test_bot.py`).
- [x] Implement HMAC-SHA256 signature generation (`compute_webhook_signature`) attaching `X-Hub-Signature-256` and `X-Signature-Timestamp` headers (`webhook.py`).
- [x] Expose webhook secret configuration with secure masking in `/api/webhook` (`dashboard.py`).
- [x] Add HMAC secret key input and signature status badge in Command Center UI (`templates/index.html`).
- [x] Add unit test suite for webhook signature computation and secret masking in `test_bot.py`.
- [x] Implement target audience profiles schema and persona overrides (`db.py`).
- [x] Wire persona override resolution into Twitter bot polling cycle (`bot.py`).
- [x] Implement `/api/targets` REST endpoint with CRUD capabilities (`dashboard.py`).
- [x] Wire Target Routing table and profile manager into Command Center (`templates/index.html`).
- [x] Expand unit test suite with target profile CRUD and routing tests (`test_bot.py`).
- [x] Implement multi-theme visual meme card styles (`dark`, `cyberpunk`, `solar`, `clean`) in `meme_generator.py`.
- [x] Expose theme selection and binary file streaming download in `/api/meme/download` (`dashboard.py`).
- [x] Add theme selector dropdown and Download PNG Card button in Command Center UI (`templates/index.html`).
- [x] Add automated unit tests for meme card themes and binary download attachments (`test_bot.py`).
- [x] Implement multi-account scheduling queue schema and attribution (`db.py`, `scheduler.py`).
- [x] Expose account handle filtering and breakdown in `/api/schedule` (`dashboard.py`).
- [x] Wire account profile selector and badge indicators in Scheduled Tweet Queue table (`templates/index.html`).
- [x] Add automated tests for multi-account scheduling persistence and APIs (`test_bot.py`).
- [x] Implement multi-account queue breakdown and federation health details in performance digests (`digest.py`, `generate_digest.py`, Command Center UI).
- [x] Implement dynamic tone variation and content rephrasing engine (`joke_generator.py`, `/api/content/rephrase`, Command Center UI).
- [x] Implement visual meme card media theme attachments in scheduled tweets (`db.py`, `scheduler.py`, `dashboard.py`, Command Center UI).
- [x] Implement dynamic multi-platform syndication metrics discovery and windowed federation engagement deltas (`db.py`, `digest.py`, `templates/index.html`).
- [x] Implement multi-image composite infographic generator and grid layouts (`meme_generator.py`, `dashboard.py`, Command Center UI).
- [x] Implement AI-driven smart layout auto-selection and heuristic reasoning engine (`meme_generator.py`, `dashboard.py`, Command Center UI).
- [x] Refine scheduled queue and digest pipeline visibility scaling for multi-week queues (`dashboard.py`, Command Center UI).

# Future Explorations
- [ ] Explore Enterprise X webhook endpoints for event-driven tweet triggers.

# Shipped v0.39.0 (2026-12-21)
- [x] Autonomous multi-panel infographic scheduling with auto-selected visual layouts (`db.py`, `scheduler.py`, `dashboard.py`, Command Center UI).
- [x] CI trio green: 111/111 unit tests, flake8 clean, `bot.py --dry-run` exit 0.

# Shipped v0.39.2 (2026-12-22)
- [x] P1: OpenAI `chat.completions.create()` timeout (`joke_generator.py:163,231`) — both calls now `timeout=20` with offline fallback; `/api/content/rephrase` returns instead of hanging.
- [x] Doc sync: `VERSION.md`/`CHANGELOG.md`/`MEMORY.md`/`DEPLOY.md` already on 0.39.2; `ROADMAP.md` Phase 5 header + fix line synced this pass (file-only, no behavior change).

# Shipped v0.39.1 (2026-12-21)
- [x] P0: restored Runtime Diagnostics Logs card (`#log-terminal`) + null-guarded `fetchLogs()` + `test_index_route` lock; CDP re-sweep green.
- [x] Live QA sweep (2026-12-21): fresh 5003 server — `/`, `/api/stats`, `/api/schedule`, `/api/digest`, `/api/syndication/metrics`, `/api/logs` all 200; 2 stale `[QA-AUDIT-TEST]` rows cleaned via DELETE + read-back; graceful shutdown verified.
- [ ] Muse.ai-side sweep (blocked: no project-specific thread, no sanctioned post route — needs Robert's Muse.ai project thread).

# Cycle Gap Extraction (2026-12-21 — venv runs, all verified)
- [x] Verified `scheduler.get_pending_due_tweets` T-normalizes (`scheduler.py:72`); `/api/schedule` calendar also normalizes (`dashboard.py:664`). No miss — CLOSED.
- [x] Clarified `generate_digest --format both` = markdown+json only by design; `test_bot.py:1202-1206` expects exactly that. No change — CLOSED.
- [x] Packaging gap (P1): added missing `Pillow==13.0.0` to `requirements.txt`; venv install clean — CLOSED.
- [x] Fixed 3 pre-existing HEAD test failures: stale `test_index_route` (template now says Command Center per docs), `--format stdout` cp1252 crash on Windows (UTF-8 fallback in `generate_digest.py`), rotted fixed date in `test_schedule_with_media_theme` (now future-relative). Full suite 110/110 green in project `.venv` (Python 3.12.11), `flake8` clean, `bot.py --dry-run` exit 0.
- [x] Edge QA: dashboard on 127.0.0.1:5001 returned 200 on `/`, `/api/stats`, `/api/schedule`, `/api/digest`, `/api/syndication/metrics`; graceful `/api/shutdown` verified (process exited 0). Muse.ai sweep not run: only a generic Muse chat tab exists, no project thread, no sanctioned post route.
- [ ] Next: Phase 5 autonomous visual scheduling (ROADMAP) as v0.39.0.

# Cycle Gap Extraction (2026-12-22 — file-only + CDP/live fetch, v0.39.1 preserved)
- [x] Gap-to-doc sync re-verified by reads: GAP_REPORT 4/4 CLOSED (`test_bot.py:166-190`); COVERAGE_GAPS 3/3 CLOSED (`TestAnalyticsTracker :417-437`, sqlite Error `:399-414`, `get_twitter_client :441-450`); `generate_digest --format both` = markdown+json by design (`generate_digest.py:44,62,105`, asserted `test_bot.py:1204-1206`); scheduler + calendar T-normalize (`scheduler.py:124-127`, `dashboard.py:675`); ERROR_BOUNDARIES needs no change; UNCOVERED_SCENARIOS stays Tier 3.
- [x] Parity re-verified by reads: 26 routes (`/` + 25 APIs), `#log-terminal` + null-guarded `fetchLogs()`, one Command Center surface, key `onclick` handlers resolve to defined JS functions.
- [x] Liveness (web_fetch): CDP `:9222` reachable, no project dashboard tab, no project Muse.ai thread; `5001`/`5002` refused (10061) — no live crawl. Muse.ai sweep still blocked.
- [ ] Shell-dependent legs blocked: CI trio, live server, Edge attach, commit/push need host repair; no version bump.
