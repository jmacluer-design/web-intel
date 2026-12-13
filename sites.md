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

## Solver Service Recommendations (not purchased)

If Michael approves a solver later, these are the candidates:
1. **2Captcha** — oldest, supports Turnstile/reCAPTCHA/hCaptcha, ~$0.6-3/1000 solves.
2. **CapSolver** — modern API, good Turnstile support, ~$1-3/1000.
3. **No solver** (preferred): official API, our own session, or human via request_sign_in. Michael's standing preference is fewer third-party dependencies.
