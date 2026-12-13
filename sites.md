# Site-Specific Fetch Methods

This file records what works for each site we scrape. Update after every successful or failed fetch.

## Format

For each site:
- **Site**: Domain/name
- **Method**: API endpoint, HTTP headers needed, browser automation approach
- **Rate limit**: What we've observed (requests/min, daily caps)
- **Failure mode**: Captcha type, rate limit message, geo-block, etc.
- **Legitimate route**: Official API, signed-in session, approved solver service, human-only
- **Cost**: If applicable (API fees, solver credits, time cost)
- **Last verified**: CT timestamp

---

## Sites

### Hugging Face
- **Site**: huggingface.co
- **Method**: Direct HTTP works for model cards and API endpoints. Browser automation not needed for public data.
- **Rate limit**: Not observed yet (no aggressive scraping done)
- **Failure mode**: None observed on public pages
- **Legitimate route**: Official API available at huggingface.co/api/
- **Cost**: Free for public data
- **Last verified**: 2026-12-13 10:03 CT

### GitHub
- **Site**: github.com
- **Method**: Direct HTTP works for public repos. API at api.github.com preferred.
- **Rate limit**: 60 req/hour unauthenticated, 5000 req/hour authenticated
- **Failure mode**: None observed on public pages
- **Legitimate route**: GitHub REST API or GraphQL API with token
- **Cost**: Free for public data
- **Last verified**: 2026-12-13 10:03 CT

### Vast.ai
- **Site**: vast.ai
- **Method**: Documentation at docs.vast.ai is static. Search page (vast.ai/search) returns 404 — may require authentication or have moved.
- **Rate limit**: Unknown
- **Failure mode**: /search → 404, redirects to docs
- **Legitimate route**: Vast.ai API (requires API key from console)
- **Cost**: GPU rental costs vary; API access likely free with account
- **Last verified**: 2026-12-13 10:04 CT
