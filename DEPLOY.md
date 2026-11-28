# DEPLOY — ll-gift-gab-co-mckenzie (LL Gift & Gab Co., McKenzie TN)

Card t_b4a76802 · built 2026-11-28 · template v2, 9 pages (7 core + 404 + thanks), facts-only.

## Live topology (co-host, account project cap)
- GitHub: github.com/gnaritas/ll-gift-gab-co-mckenzie (public, no secrets)
- Railway workspace: "Ramon Leon's Projects" (bb7847d9-4d70-4c84-906c-94c0a92e34a1)
- Project (shell): tavernatwestbend — id a9f8998d-500b-4f0f-9437-63a8ae25094a
  (registry row 2685 type=no — never contacted, zero live pitch; dead-shell co-host rule 2026-11-25)
- Service: ll-gift-gab-co-mckenzie (record service/ids here after deploy)
- Domain: ll-gift-gab-co-mckenzie-demo.up.railway.app (noindex on every page + X-Robots-Tag)
- Node 22 via railway.json (RAILFILE builder, npm install --no-audit --no-fund, start `node server.js`)
- Secrets: BREVO_API_KEY (xkeysib…, same lane relay key as siblings)

## Form path
POST /contact → server.js → Brevo v3 HTTP API (htmlContent/textContent) → jarvis+websites@onsmalltalk.com
(subject line carries "LL Gift & Gab Co. website message from …"). 303 → /thanks. No SMTP.
Fail-closed: 400 name/message guard, 502 relay failure, MAILERR-401 auth guard.

## Regenerate + deploy
```
python3 build_pages.py && python3 make_og.py
python3 /Users/rleon/sites/_verify.py public https://ll-gift-gab-co-mckenzie-demo.up.railway.app
railway up -d -y -s ll-gift-gab-co-mckenzie   # from repo dir, project linked to tavernatwestbend
```

## Notes
- Owner fact: grand opening Friday 2026-11-27 (WBBJ-TV coverage + chamber dedication);
  categories antiques/collectibles/handmade crafts (WBBJ headline); intro quote + phone +
  email self-published on own FB Page (logged-out re-read + JS-side djb2 digit-truth hash 2026-11-28).
- Hours: GBP data block carries NO openingHours; none published anywhere → omitted, "call ahead" line instead.
- Own domain llgiftgabco.com registered 2026-11-23, currently a Shopify password-wall (no public content;
  see site_facts.json own_domain_wall). No-site claim holds at build. If the owner un-walls it, the
  pitch-lane revival guard must check llgiftgabco.com content tokens (NOT the coming-soon pattern).
- Map embed keyless eager (no lazy — full-page capture rule). Pixel: GET /open?t=<token>.
- Pilot arm v7 (sha256(slug)%2=1), care line $39 quoted (pilot-row format, uid 3031 precedent).
