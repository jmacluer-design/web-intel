# web-intel

Web scraping knowledge base and CLI for RDW Labz / Cluer Holdings agents.

## Structure

- **KNOWLEDGE.md** — dated summaries of fetched pages; agents read this instead of re-browsing. Newest first, with source URL, CT timestamp, summary, expiry, and method.
- **sites.md** — per-site method / rate / failure mode + captcha route table with legitimate paths only. Includes comprehensive inventory of existing tooling on 5090/dev5/z13.
- **webfetch.py** — CLI: `python3 webfetch.py <url>` tries API → HTTP → browser, reports captcha with provider name instead of guessing.
- **README.md** — this file.

## Quick Start

```bash
# Clone the repo
git clone https://github.com/jmacluer-design/web-intel.git /home/cluer/Projects/web-intel

# Install dependencies (or use existing venv)
pip install requests pytz

# Make executable
chmod +x /home/cluer/Projects/web-intel/webfetch.py

# Fetch a URL
python3 /home/cluer/Projects/web-intel/webfetch.py https://huggingface.co/api/models/Qwen/Qwen3-Coder-30B-A3B-Instruct
python3 /home/cluer/Projects/web-intel/webfetch.py --json https://github.com/QwenLM/Qwen3
```

## Inventory Status

**As of 2026-12-13 10:15 CT:**

- ✅ **Repo created**: jmacluer-design/web-intel (GitHub)
- ✅ **Structure committed**: KNOWLEDGE.md, sites.md, webfetch.py, README.md
- ✅ **5 proof fetches completed**: HF model card (browser), HF API (HTTP), GitHub releases (browser, empty), Vast.ai search (browser, 404), Wayfair (browser, captcha)
- ✅ **Captcha route table built**: Wayfair hits Cloudflare Turnstile; legitimate routes documented (API partner program, signed-in session, or human)
- ✅ **Inventory complete** (5090 Keeper, read-only on all three boxes):
  - Browser/Playwright installs found on 5090-box and z13; dev5 uses Manic's live browser engine
  - No live scrapers exist for Wayfair/Vast.ai/most targets we care about
  - Captcha detection exists (Manic's login-fill.ts, health.ts) but no solving capability; no solver keys anywhere
  - z13's browser-station.service is broken (149k restarts due to DISPLAY mismatch), but API/MCP healthy
  - Vast rentals all dead: count 1, instance exited/stopped; no vastai CLI installed
- ⏳ **Gitea remote push pending**: Needs shell access to push to 100.113.55.26:2222

## Rules

1. **API first, then HTTP, then browser**: Always try official API endpoint before HTTP scraping. Fall back to browser only when needed.
2. **Record per-site method**: After every fetch, update sites.md with method, rate limit, failure mode.
3. **Summarize into KNOWLEDGE.md**: Dated entries (3-5 lines), source URL, CT timestamp, expiry. Newest first. Archive old entries to dated files.
4. **Captcha handling**: Report the provider name (Cloudflare, reCAPTCHA, hCaptcha). Never bypass. Legitimate routes only: official API, signed-in session, approved solver service (requires Michael's approval), or human via request_sign_in.
5. **No heavy browsers on 5090**: Use dev5 for browser automation while GPU lease/strata lane is active.
6. **Cite sources**: Mark anything unverified. Never fake numbers or timestamps.

## Next Steps

1. **Push to Gitea**: Once shell access is available, add remote `100.113.55.26:2222` and push.
2. **Integrate webfetch.py**: Make it the standard fetch tool for agents. Replace ad-hoc scraping with `webfetch <url>`.
3. **Add more sites**: Expand sites.md as new fetch targets are proven.
4. **Fix z13 browser-station.service** (optional): Needs Michael's ok for unit-env change to real X display or Wayland ozone flag.

## Maintenance

- **KNOWLEDGE.md**: Archive entries older than 30 days to `archive/2026-Q4.md` or similar.
- **sites.md**: Update after every new site fetch. Mark stale entries with last-verified date.
- **webfetch.py**: Enhance browser fallback when Playwright/Puppeteer is available on a box.

---

**Owner**: Web Wizard (Michael's internet wizard for RDW Labz / Cluer Holdings)  
**Canonical location**: `/home/cluer/Projects/web-intel/` on dev boxes  
**GitHub mirror**: https://github.com/jmacluer-design/web-intel  
**Gitea remote**: 100.113.55.26:2222 (push pending)