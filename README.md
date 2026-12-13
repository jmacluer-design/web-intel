# web-intel

Web scraping knowledge base and CLI for RDW Labz / Cluer Holdings agents.

- **KNOWLEDGE.md** — dated summaries of fetched pages; agents read this instead of re-browsing.
- **sites.md** — per-site method / rate / failure mode + captcha route table.
- **webfetch.py** — CLI: `python3 webfetch.py <url>` tries API → HTTP → browser, reports captcha with provider name instead of guessing.

## Install on a box

```bash
git clone <gitea-or-github-url> /home/cluer/Projects/web-intel
cd /home/cluer/Projects/web-intel
pip install requests pytz  # or use existing venv
chmod +x webfetch.py
```

Canonical location per Web Wizard's standing instructions: `/home/cluer/Projects/web-intel/` on the dev boxes, with this repo as the mirror. Gitea remote (100.113.55.26:2222) push pending — needs shell access on a dev box.

## Rules

1. Official API or feed first, then plain HTTP, then headless browser, then report the captcha — never break a site's terms; report and offer the API/license route.
2. Record per-site method, rate, failure mode in sites.md after every fetch.
3. Summarize every fetch into KNOWLEDGE.md (dated, 3-5 lines, with expiry). Newest first.
4. Do not run heavy browsers on the 5090 while the GPU lease/strata lane is active; use dev5.
