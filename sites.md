# Site-Specific Fetch Methods

This file records what works for each site we scrape. Update after every successful or failed fetch.

## Captcha Route Table

Legitimate routes only. No solver purchases or signups without Michael's approval.

| Site | Captcha hit? | Provider | Legitimate route | Cost | Notes |
|------|--------------|----------|------------------|------|-------|
| Hugging Face (huggingface.co) | No | — | Official API at /api/ (free, no key for public models) | Free | Best route: API over browser |
| GitHub (github.com) | No | — | REST/GraphQL API with token; 60/h unauth, 5000/h auth | Free | Token via Manic credential store |
| Wayfair (wayfair.com) | YES (2026-12-13 10:05 CT) | Cloudflare Turnstile / Press & Hold | (1) Wayfair Affiliate/API partner program — needs signup by Michael; (2) our own signed-in session; (3) human solve. Do NOT bypass. | API: free w/ affiliate acct; human: time cost | ToS forbids scraping; report and offer API route per policy |
| Vast.ai (vast.ai) | No captcha, but /search is 404 | — | Official API (console.vast.ai, API key from account) | Free w/ account | Search scraping route does not exist |
| Cloudflare-protected targets (generic) | When challenged | Cloudflare Turnstile | (1) site's own API if one exists; (2) our signed-in session on a real browser profile; (3) approved solver service — Michael must approve first; (4) flag to human via request_sign_in | Solver services ~$1-3/1000 solves (2Captcha, CapSolver) — RECOMMEND ONLY, not bought | Never break ToS; prefer API/license |

## Per-Site Details

### Hugging Face
- **Site**: huggingface.co
- **Method**: API first (https://huggingface.co/api/models/{id}), HTML fallback. Browser never needed for public data.
- **Rate limit**: Not observed; be polite (<1 req/s)
- **Failure mode**: None observed
- **Route**: Official API, free
- **Verified**: 2026-12-13 10:04 CT

### GitHub
- **Site**: github.com / api.github.com
- **Method**: REST API with token. Repo releases, tree, contents all via API.
- **Rate limit**: 60/h unauthenticated, 5000/h authenticated per token
- **Failure mode**: 404 for missing resources (e.g. QwenLM/Qwen3 has zero releases — that is a real 404, not a block)
- **Route**: API with token stored in Manic credentials
- **Verified**: 2026-12-13 10:03-10:04 CT

### Vast.ai
- **Site**: vast.ai
- **Method**: docs.vast.ai is static (Mintlify). Search/marketplace requires signed-in console; API needs an API key.
- **Failure mode**: /search → 404 redirect to docs. No public listing endpoint found.
- **Route**: Official API with account API key
- **Verified**: 2026-12-13 10:04 CT

### Wayfair
- **Site**: wayfair.com
- **Method**: Blocked at first request from this network: HTTP 429 + Cloudflare human-verification iframe.
- **Failure mode**: 429 rate-limit + Turnstile press-and-hold challenge on homepage, from a datacenter/browser-automation IP.
- **Route**: API partner program or human; scraping forbidden by ToS.
- **Verified**: 2026-12-13 10:05 CT

## Existing Tooling Inventory (2026-12-13 10:15 CT)

**From 5090 Keeper's read-only inventory of 5090-box, dev5, and z13:**

### Browser/Playwright Installs

| Box | Path | What it does | Last run |
|-----|------|--------------|----------|
| **5090-box** | `~/.cache/ms-playwright/{chromium-1255,webkit-2388}` | Playwright browser builds for rdw-floor and nso-fleet-maintenance (playwright-core 1.65.x) | dirs written 2026-12-04/12-06 |
| **5090-box** | `~/.agent-browser/browsers/chrome-158.0.8127.88/chrome` | Google Chrome for Testing 158 headless/headed binary | installed 11-27 05:40 |
| **dev5** | `~/Projects/manic/server/browser/` | Manic's live browser engine (CDP driver, per-bot profiles) — this is the active browser surface for all Manic bots | processes up now; newest profile 12-13 10:02 |
| **z13** | `~/browser-station/` + `browser-station.service` | Headed-Chromium station for host-conditional sites (ShipStation 403 case), API/MCP/human+tunnel units up since 2026-11-24 05:47, but **service crash-looping** (NRestarts=149,694) | Chromium on :9227 not running; API healthy |
| **z13** | `~/.cache/ms-playwright/{chromium-1255}` + `~/.local/bin/playwright` | Playwright CLI + Python package (playwright 3.14 in ~/.local/lib/python3.14/site-packages) | — |

### Captcha Detection vs Solving

| Box | Path | What it does |
|-----|------|--------------|
| **dev5** | `~/Projects/manic/server/login-fill.ts` (L137) | Login autofill; only **detects** reCAPTCHA/hCaptcha/Turnstile/arkose iframes, never solves them |
| **dev5** | `~/Projects/manic/server/browser/cdp/health.ts` (L34/67) | Classifies "Cloudflare Turnstile / challenge / reCAPTCHA / hCaptcha" pages |
| **All boxes** | — | **No captcha-solver keys exist** (no 2captcha, capsolver, anti-captcha in code/.env/configs). Browserbase stealth/proxy env names present in `~/.hermes/.env` but not used for solving. |

### Scraper Scripts

| Box | Path | What it does | Last run |
|-----|------|--------------|----------|
| **5090-box** | `~/Projects/rdw-floor/tools/woot-{import,roster,rules,vm-sheet}.mjs` + `web/woot-{gate,sync}.js` | Woot desk: **CSV/XLSX importers, not site scrapers** ("reads ONLY the files named below") | 12-09 18:30 |
| **dev5** | `~/Projects/corpus-catalogue/recovery-20261213/scrapers.py` | Compares trafilatura 2.4.0 vs markdownify 1.2.4 on identical offline page bytes — offline extractor test, no live crawling | 12-13 01:17 |
| **dev5** | `~/Projects/bingo-bench-20261213/bingo-auctions/scripts/import-d2l-manifest.mjs` | Imports a **D2L Wayfair-returns manifest JSON** (owner's "d2l fetch" app drops files in Drive) into the manifest pool — no fetching itself | 12-13 09:58 |
| **z13** | `~/workspace/cloudflare-phase1-artifacts/crawl.py` | Mirrors a Workers-with-Assets site's public asset URLs (crawl-based), logs every URL | 11-23 19:46 |

### Trend Scout / Skill Outputs

| Box | Path | What it does | Last run |
|-----|------|--------------|----------|
| **dev5** | `~/Projects/skilldojo/TREND-{GIT,HF,REDDIT,X,DAILY,OVERNIGHT}*.md` | Trend Scout / skill-dojo scan outputs | newest `TREND-OVERNIGHT-20261213.md` 12-13 07:48 |
| **dev5** | `~/.manic/skills-library/skills/cited-trend-scan/SKILL.md` (v2.1.0) + `skills/skill-dojo-sweep/` | The scan procedure itself | 12-12 08:07 |

### Wayfair/D2L/Woot Scrapers in D2L and PORF Work

| Box | Path | What it does |
|-----|------|--------------|
| **dev5** | `~/Projects/Lotter2.0/samples/inputs/wayfair-sample-manifest.csv` | Sample data only (12-01) — no Wayfair scraper here |
| **dev5** | D2L manifest import path above | Imports pre-fetched JSON from owner's "d2l fetch" app, does not scrape Wayfair directly |

### Hermes/Manic Browser Configs

| Box | Path | What it does |
|-----|------|--------------|
| **5090-box** | `~/.hermes/config.yaml` → `browser:` | Hermes browser_exec: `cloud_provider: nous`, `use_real_profile: true`, `inactivity_timeout: 120` |
| **z13** | `~/.hermes/config.yaml` → `browser.executable_path` | Points at chromium-1248 (not installed; cache has 1255) — **config is stale** |

### Key Findings

1. **No live scrapers exist** for Wayfair, Vast.ai search, or most targets we care about. The D2L/Woot tools are importers, not scrapers.
2. **Captcha detection exists** (Manic's login-fill.ts and health.ts) but no solving capability. No solver keys anywhere.
3. **Browser infrastructure is live on dev5** via Manic's own engine (CDP driver, per-bot profiles). This is the active browser surface for all Manic bots today.
4. **z13's browser-station.service is broken** (149k restarts due to DISPLAY=:0 vs Wayland X sockets :21/:99), but its API/MCP/handoff/tunnel are healthy. Fix requires Michael's ok for unit-env change.
5. **Playwright builds exist on 5090 and z13** but dev5 has none (only .links cache). Any Playwright script on dev5 must use system Chrome or install browsers first.
6. **Vast rentals are all dead**: `GET /instances/?owner=me` returns count 1, instance 63257809 exited/stopped. No vastai CLI installed anywhere. Old Hermes wrappers (pids 1838964/1841721) were issuing start/stop calls but are gone now.

## Solver Service Recommendations (not purchased)

If Michael approves a solver later, these are the candidates:
1. **2Captcha** — oldest, supports Turnstile/reCAPTCHA/hCaptcha, ~$0.6-3/1000 solves.
2. **CapSolver** — modern API, good Turnstile support, ~$1-3/1000.
3. **No solver** (preferred): official API, our own session, or human via request_sign_in. Michael's standing preference is fewer third-party dependencies.