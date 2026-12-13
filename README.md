# web-intel

The shared web-intel knowledge base for RDW Labz / Cluer Holdings bots.

Canonical repo: Gitea `RDW-Labz/web-intel` (private, holds the evidence tree).
This GitHub repo is the public mirror of the knowledge file and per-site memory.

## Files

- **KNOWLEDGE.md** — dated summaries of what we read: source URL, read-at CT,
  3–5 line summary, why it matters, expiry. Newest first, index at the top.
  Agents read this before browsing. Captcha route costs are entry 1.
- **SITES.md** — per-site memory: method that worked, fetches/ok/failed, robots
  verdict, last failure. This is what stops a bot re-solving a site.

## Rules

1. Order of attack: official API/feed → plain HTTP → headless render → captcha
   route. robots.txt is checked and obeyed on every fetch; a disallowed path is
   not fetched and the entry names the API/licence route instead.
2. Legitimate captcha routes only: the site's own API, our own signed-in session,
   an approved solver vendor where the site permits automation, or a human flag.
   Never break a site's terms; report and offer the API/licence route.
3. A licence or price claim must quote the page. If the page does not say it, the
   entry says UNVERIFIED.
4. Every entry expires. Re-read on expiry; do not silently extend.
5. Summaries, never page dumps. The extracted text and its sha256 stay in the
   private repo so any citation can be re-read and hash-checked.

## Provenance

All content here was read 2026-12-13 by the Web Wizard lane
(`RDWLabz-webintel/1.0` UA, 1 request/second) and re-verified the same day:
16 of 16 cited quotes were still present on their live pages.
