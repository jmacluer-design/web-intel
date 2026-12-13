# Web Intelligence Knowledge Base

This is the canonical knowledge file for agents needing web data. Each entry summarizes what was fetched, when, and why it matters.

## Format

Each entry follows this structure:
- **Source**: URL
- **Fetched-at**: CT timestamp (America/Chicago)
- **Summary**: 3-5 line summary of content
- **Why it matters**: Which company/bot/task needs this
- **Expiry**: When this info becomes stale (if applicable)
- **Method**: How it was fetched (API, HTTP, browser, captcha route)
- **Status**: success / failure / captcha-blocked

Newest entries first. Archive old entries to dated files.

---

## Entries

### 2026-12-13 10:03 CT · Hugging Face Qwen3-Coder Model Card
**Source**: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct  
**Fetched-at**: 2026-12-13 10:03 CT  
**Summary**: Qwen3-Coder-30B-A3B-Instruct model card loaded successfully via browser. Model is a 30.5B parameter MoE (128 experts, 8 active) for text generation with transformers library. Apache-2.0 license, 1.74M downloads, 1.37k likes. Supports agentic coding and tool use via chat template.
**Why it matters**: RDW Labz model line — Manic Model Works needs this as base for distillation and quantization ladder (phases 1-3).
**Expiry**: Model metadata stable; re-check if Qwen releases new version.
**Method**: Browser automation (Manic browser tool)
**Status**: success

### 2026-12-13 10:04 CT · Hugging Face API — Qwen3-Coder Metadata
**Source**: https://huggingface.co/api/models/Qwen/Qwen3-Coder-30B-A3B-Instruct  
**Fetched-at**: 2026-12-13 10:04 CT  
**Summary**: Full model metadata via API: config.json, chat_template.jinja, 16 safetensors shards (61 GB total), tokenizer files. Model SHA b2cff646eb4bb1d68355c01b18ae02e7cf42d120, last modified 2025-12-03. API returns complete JSON with all file listings and model index.
**Why it matters**: Distill Lab needs exact file list and config for teacher→student distillation pipeline. File paths critical for selective download.
**Expiry**: Stable unless Qwen updates model (check lastModified).
**Method**: Direct HTTP to API endpoint
**Status**: success

### 2026-12-13 10:04 CT · GitHub — QwenLM/Qwen3 Releases Page
**Source**: https://github.com/QwenLM/Qwen3/releases  
**Fetched-at**: 2026-12-13 10:04 CT  
**Summary**: Repository has no releases published. API endpoint /repos/QwenLM/Qwen3/releases/latest returns 404. Page shows "There aren't any releases here" with link to docs.
**Why it matters**: Manic Model Works should not wait for official releases; use main branch or tagged commits from HF model card instead.
**Expiry**: Check monthly for new releases.
**Method**: Browser automation
**Status**: success (empty result)

### 2026-12-13 10:04 CT · Vast.ai — Search Page
**Source**: https://www.vast.ai/search?os=Linux&storage=100&rented=true  
**Fetched-at**: 2026-12-13 10:04 CT  
**Summary**: Search page returns 404. URL redirects to docs.vast.ai overview page instead of showing search results. The /search path may require authentication or has been removed.
**Why it matters**: Farm Foreman and New York Keeper need GPU pricing data; must use Vast.ai API (requires account) or manual console checks instead of scraping search.
**Expiry**: Unknown — site structure may change.
**Method**: Browser automation
**Status**: failure (404)

### 2026-12-13 10:05 CT · Wayfair — Homepage
**Source**: https://www.wayfair.com/  
**Fetched-at**: 2026-12-13 10:05 CT  
**Summary**: Homepage returns HTTP 429 with Cloudflare "Human verification challenge" iframe. Page shows "Press & Hold" button for captcha. Access denied after single request.
**Why it matters**: PORF Dojo and Dispatch Desk cannot scrape Wayfair listings directly. Must use official Wayfair API partner program or approved data provider.
**Expiry**: Captcha blocks may reset; retry with different IP/session if needed.
**Method**: Browser automation
**Status**: captcha-blocked (Cloudflare)

---

## Summary Table

| Site | Method | Status | Time (CT) | Notes |
|------|--------|--------|-----------|-------|
| Hugging Face model card | Browser | ✅ success | 10:03 | Full page loaded |
| HF API endpoint | HTTP | ✅ success | 10:04 | JSON metadata, fast |
| GitHub releases page | Browser | ✅ success (empty) | 10:04 | No releases exist |
| Vast.ai search | Browser | ❌ failure | 10:04 | 404, redirects to docs |
| Wayfair homepage | Browser | 🔒 captcha | 10:05 | Cloudflare challenge |

**Total fetches**: 5  
**Success rate**: 3/5 (60%) — 2 failures are expected (no releases, 404 search)  
**Captcha blocks**: 1 (Wayfair)
