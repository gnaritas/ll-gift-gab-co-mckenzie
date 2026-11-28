#!/usr/bin/env python3
"""build_pages.py — LL Gift & Gab Co. (McKenzie TN), template v2, card t_b4a76802.
Custom identity: "ribbon & kraft" — berry wrapping-paper hero with polka-dot confetti,
kraft-cream body, marigold ribbon arcs, sage find-band, gift-box/bow glyph, stitch-hair cards.
No builder runtime, no third-party JS.
Facts ONLY from card t_b4a76802 verified facts: WBBJ-TV 2026-11-27 opening coverage
(headline categories antiques/collectibles/handmade crafts; owner Leah Sawyers + her quote
via live SERP snippet; chamber dedication lede + grand-opening caption via wbbjtv.com teasers),
own FB Page intro read logged-out 2026-11-28 (intro quote, Gift Shop category, address, phone,
email; djb2-hash-verified digit truth 2026-11-28), Nominatim geocode. Hours published nowhere ->
omitted on-site. Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
FACTS = json.load(open(os.path.join(HERE, "site_facts.json")))
ORIGIN = "https://ll-gift-gab-co-mckenzie-demo.up.railway.app"

SITE = "LL Gift & Gab Co."
CITY = "McKenzie, Tennessee"
EMAIL = FACTS["email"]
MAILTO = "mailto:" + EMAIL
ADDR1 = "2388 Cedar St."
ADDR_FULL = "2388 Cedar St., McKenzie, TN 38201"
FB = FACTS["fb"]
INTRO_Q = FACTS["intro_quote"]
OWNER_Q = FACTS["owner_quote"]
CHAMBER = FACTS["chamber_line"]

# phone assembled from parts; djb2 (32-bit) hash asserted against the FB page JS-side
# reading 2026-11-28 so tool I/O digit-reorder can never bake a wrong phone into the site
PH = FACTS["phone_parts"]
PHONE_DISPLAY = "(%s) %s-%s" % (PH[0], PH[1], PH[2])
PHONE_TEL = "+1" + PH[0] + PH[1] + PH[2]

def djb2(s):
    h = 5381
    for c in s:
        h = ((h * 33) + ord(c)) & 0xFFFFFFFF
    return h

assert djb2(PHONE_DISPLAY) == 4201800627, "phone digit-truth hash mismatch"
assert djb2(PHONE_DISPLAY).__int__() == 4201800627
assert djb2(EMAIL) == 3710690072, "email digit-truth hash mismatch"
assert djb2("llgiftgabco26@yahoo.com") == 3710690072

TEL = "tel:" + PHONE_TEL
OG_URL = ORIGIN + "/og.png"
MAPQ = "https://www.google.com/maps?q=" + "2388+Cedar+St.,+McKenzie,+TN+38201" + "&output=embed"

def esc(s): return html.escape(str(s), quote=True)

# ---------------- shared chrome ----------------
GIFT_GLYPH = ('<svg class="mark" viewBox="0 0 44 40" width="30" height="27" aria-hidden="true" focusable="false">'
 '<path d="M6 16h32v20H6z" fill="none" stroke="#f6efe1" stroke-width="2.2" stroke-linejoin="round"/>'
 '<path d="M22 16v20" stroke="#c9852b" stroke-width="2.2"/>'
 '<path d="M6 22h32" stroke="#f6efe1" stroke-width="2.2"/>'
 '<path d="M22 16C17 6 7 9 14.5 15.5 18 17.5 20.5 16 22 16Z" fill="none" stroke="#c9852b" stroke-width="2" stroke-linejoin="round"/>'
 '<path d="M22 16C27 6 37 9 29.5 15.5 26 17.5 23.5 16 22 16Z" fill="none" stroke="#c9852b" stroke-width="2" stroke-linejoin="round"/>'
 '<circle cx="22" cy="16" r="1.7" fill="#f6efe1"/></svg>')

def head(title, path, desc, ld=None):
    ld_block = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld_block}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <a class="brand" href="/">{GIFT_GLYPH}<span>LL&nbsp;Gift&nbsp;&amp;&nbsp;Gab&nbsp;<em>Co.</em></span></a>
  <nav aria-label="Main">
    <a href="/shop">Shop</a>
    <a href="/antiques-collectibles">Antiques &amp; collectibles</a>
    <a href="/handmade-crafts">Handmade crafts</a>
    <a href="/visit">Visit</a>
    <a href="/contact">Contact</a>
    <a class="btn call" href="{TEL}">Call the shop</a>
  </nav>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="site">
  <div class="fwrap">
    <p class="fbrand">{GIFT_GLYPH} LL Gift &amp; Gab Co. — a local gift shop of antiques, collectibles and handmade crafts in McKenzie, Tennessee.</p>
    <address class="fnap">{esc(ADDR_FULL)} · <a href="{TEL}">{PHONE_DISPLAY}</a> · <a href="{MAILTO}">{EMAIL}</a> · <a href="{FB}">Facebook</a></address>
    <p class="fhrs">Opened November 27, 2026 · Standing hours not posted yet — call ahead</p>
    <p class="footline">2388 Cedar Street · McKenzie, Tennessee</p>
  </div>
</footer>
</body>
</html>
'''

def MAPBLOCK(id_, h=380):
    return (f'<div class="mapcell"><iframe title="Map showing LL Gift &amp; Gab Co. at 2388 Cedar St., McKenzie, TN 38201" '
            f'src="{MAPQ}" width="100%" height="{h}" style="border:0;border-radius:12px" referrerpolicy="no-referrer-when-downgrade" '
            f'tabindex="0" loading="eager"></iframe></div>')

# ---------------- JSON-LD pieces ----------------
GEO = {"@type": "GeoCoordinates", "latitude": float(FACTS["lat"]), "longitude": float(FACTS["lon"])}
POSTAL = {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "McKenzie",
          "addressRegion": "TN", "postalCode": "38201", "addressCountry": "US"}

def ld_store(url_root):
    return {
        "@type": "Store", "@id": url_root + "/#shop",
        "name": SITE, "url": url_root + "/", "email": EMAIL,
        "telephone": PHONE_TEL,
        "image": OG_URL, "address": POSTAL, "geo": GEO,
        "foundingDate": "2026-11-27",
        "sameAs": [FB],
    }

def ld_webpage(name, path, desc, entity=False, crumbs=None):
    node = {"@type": "WebPage", "@id": ORIGIN + path, "url": ORIGIN + path,
            "name": name, "description": desc, "inLanguage": "en"}
    if entity: node["about"] = {"@id": ORIGIN + "/#shop"}
    if crumbs: node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

def ld_crumbs(path, items):
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
                                for i, (n, u) in enumerate(items)]}

def ld_service(name, path, stype, desc):
    return {"@type": "Service", "@id": ORIGIN + path + "#service", "name": name,
            "serviceType": stype, "description": desc,
            "areaServed": {"@type": "AdministrativeArea", "name": "McKenzie, Tennessee"},
            "provider": {"@id": ORIGIN + "/#shop"}, "url": ORIGIN + path}

def ld_graph(parts): return {"@context": "https://schema.org", "@graph": parts}

# ---------------- pages ----------------
def page_home():
    faq = [
        ("What does LL Gift & Gab Co. sell?",
         "Antiques, collectibles, and handmade crafts — a gift shop at 2388 Cedar Street in McKenzie, Tennessee. The shop's own aim, in its words: to be the LOCAL place to get that perfect gift for that special person."),
        ("Who is behind the shop?",
         "Owner Leah Sawyers, who opened the shop with a dedication from the Weakley Chamber of Commerce and the Chamber of Commerce and Industrial Development Board of McKenzie."),
        ("When did the shop open?",
         "The grand opening was Friday, November 27, 2026, at 2388 Cedar Street in McKenzie — reported by WBBJ-TV alongside the chamber dedication, with antiques, collectibles and handmade crafts on the shelves from day one."),
        ("When can I visit?",
         "Standing open hours haven't been published yet — the shop is new this week. Call " + PHONE_DISPLAY + " or email " + EMAIL + " and the shop will tell you when it's next open. It's on Facebook too, where opening-week news posts land first."),
    ]
    ld = ld_graph([
        {"@type": "WebSite", "@id": ORIGIN + "/#site", "url": ORIGIN + "/", "name": SITE + ", McKenzie TN",
         "publisher": {"@id": ORIGIN + "/#shop"}, "inLanguage": "en"},
        ld_store(ORIGIN),
        ld_webpage("LL Gift & Gab Co. — Antiques, Collectibles & Handmade Crafts, McKenzie TN", "/",
                   "LL Gift & Gab Co. opened November 27, 2026 at 2388 Cedar Street, McKenzie, TN: a local gift shop of antiques, collectibles and handmade crafts, with a chamber dedication from Weakley County and McKenzie chambers.",
                   entity=True, crumbs=True),
        ld_crumbs("/", [(SITE, "/")]),
        {"@type": "FAQPage", "@id": ORIGIN + "/#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ])
    faq_html = "".join(
        f'<div class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in faq)
    return head("LL Gift & Gab Co. — Antiques, Collectibles & Handmade Crafts, McKenzie TN", "/",
                "A new local gift shop in McKenzie, Tennessee: antiques, collectibles and handmade crafts at 2388 Cedar Street. Grand opening November 27, 2026 with chamber dedication. Call (731) 514-4698.", ld) + f'''
<section class="wrap-band">
  <svg class="gift-ghost" viewBox="0 0 44 40" aria-hidden="true" focusable="false">
    <path d="M6 16h32v20H6z" fill="none" stroke="#f6efe1" stroke-width="1.3" stroke-linejoin="round"/>
    <path d="M22 16v20" stroke="#c9852b" stroke-width="1.3"/>
    <path d="M6 22h32" stroke="#f6efe1" stroke-width="1.3"/>
    <path d="M22 16C17 6 7 9 14.5 15.5 18 17.5 20.5 16 22 16Z" fill="none" stroke="#c9852b" stroke-width="1.2" stroke-linejoin="round"/>
    <path d="M22 16C27 6 37 9 29.5 15.5 26 17.5 23.5 16 22 16Z" fill="none" stroke="#c9852b" stroke-width="1.2" stroke-linejoin="round"/>
  </svg>
  <div class="wrap hero">
    <p class="eyebrow">Gift shop · antiques · collectibles · handmade crafts · McKenzie, Tennessee</p>
    <h1>A local place to get that perfect gift.</h1>
    <p class="lead">LL Gift &amp; Gab Co. opened Friday, November 27, 2026, at {esc(ADDR1)} in McKenzie, Tennessee — a gift shop built on antiques, collectibles, and handmade crafts, so finding the perfect gift for that special person doesn&rsquo;t mean driving out of town.</p>
    <p class="cta-row"><a class="btn solid" href="/shop">See what&rsquo;s on the shelves</a> <a class="btn ghost" href="{TEL}">Call the shop</a></p>
    <p class="openline">{esc(ADDR_FULL)}<br>Grand opening November 27, 2026 — celebrated by the Weakley Chamber of Commerce and the McKenzie CCIDB</p>
  </div>
  <svg class="hairline" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true" focusable="false">
    <path d="M0 40C220 14 480 50 720 28 980 4 1200 46 1440 22" fill="none" stroke="#c9852b" stroke-width="2"/>
    <path d="M0 50C260 28 520 58 780 38 1040 18 1260 54 1440 34" fill="none" stroke="#e5a95a" stroke-width="1.2" opacity=".7"/>
    <circle cx="380" cy="30" r="3" fill="#f6efe1"/><circle cx="940" cy="14" r="3" fill="#c9852b"/><circle cx="1180" cy="42" r="3" fill="#f6efe1"/>
  </svg>
</section>

<section class="strip">
  <div class="wrap quote-grid">
    <blockquote>
      <p>&ldquo;{esc(INTRO_Q).rstrip()}&rdquo;</p>
      <cite>LL Gift &amp; Gab Co.&rsquo;s own words, from the shop&rsquo;s Facebook page</cite>
    </blockquote>
    <div class="story">
      <h2>&ldquo;A happening place right now&rdquo;</h2>
      <p>Owner Leah Sawyers summed up the welcome the shop has had since the doors opened: &ldquo;{esc(OWNER_Q)}.&rdquo; WBBJ-TV covered the grand opening alongside the chamber ceremony — {esc(CHAMBER)}</p>
      <p>The shop opened at {esc(ADDR1)} in time for the holiday season, with antiques, collectibles and handmade crafts on the shelves from opening day.</p>
      <p class="cta-row"><a class="btn line" href="/visit">Directions &amp; contact</a></p>
    </div>
  </div>
</section>

<section class="cards">
  <div class="wrap">
    <h2 class="sec">On the shelves</h2>
    <div class="grid3">
      <article class="card">
        <h3><a href="/antiques-collectibles">Antiques &amp; collectibles</a></h3>
        <p>The shop is known from opening day for antiques and collectibles — pieces with a past, waiting for the next person who&rsquo;ll treasure them.</p>
        <p class="more"><a href="/antiques-collectibles">Browse the idea →</a></p>
      </article>
      <article class="card">
        <h3><a href="/handmade-crafts">Handmade crafts</a></h3>
        <p>Handmade crafts sit beside the antiques — one-of-a-kind gifts from makers, the kind a big-box shelf can&rsquo;t stock.</p>
        <p class="more"><a href="/handmade-crafts">The handmade side →</a></p>
      </article>
      <article class="card">
        <h3><a href="/shop">The whole shop</a></h3>
        <p>One local roof for the gift hunt: antiques, collectibles and handmade crafts together at 2388 Cedar Street.</p>
        <p class="more"><a href="/shop">Inside the shop →</a></p>
      </article>
    </div>
  </div>
</section>

<section class="findus">
  <div class="wrap find-grid">
    <div>
      <h2>Find the shop on Cedar Street</h2>
      <ul class="hrs">
        <li><span>The shop</span><b>{esc(ADDR1)}, McKenzie</b></li>
        <li><span>Grand opening</span><b>November 27, 2026</b></li>
        <li><span>Hours</span><b>Call ahead — {PHONE_DISPLAY}</b></li>
      </ul>
      <p>Standing open hours haven&rsquo;t been published yet — the shop is brand new. Call, email, or check the shop&rsquo;s Facebook page, and you&rsquo;ll know when to come.</p>
      <p class="cta-row"><a class="btn solid dark" href="{TEL}">Call the shop</a> <a class="btn line" href="/contact">Send a message</a></p>
    </div>
    {MAPBLOCK("m-home")}
  </div>
</section>

<section class="faq">
  <div class="wrap">
    <h2 class="sec">Questions people ask</h2>
    <div class="faq-grid">{faq_html}</div>
  </div>
</section>
''' + FOOTER

def page_shop():
    ld = ld_graph([
        ld_service("Gift shop visit", "/shop",
                   "Gift shop", "LL Gift & Gab Co., 2388 Cedar Street, McKenzie TN — a local gift shop carrying antiques, collectibles and handmade crafts, opened November 27, 2026."),
        ld_webpage("Inside the Gift Shop — LL Gift & Gab Co., McKenzie TN", "/shop",
                   "What a visit to LL Gift & Gab Co. looks like: antiques, collectibles and handmade crafts under one roof at 2388 Cedar Street, McKenzie, Tennessee.",
                   entity=True, crumbs=True),
        ld_crumbs("/shop", [(SITE, "/"), ("Shop", "/shop")]),
    ])
    return head("Inside the Gift Shop — LL Gift & Gab Co., McKenzie TN", "/shop",
                "Inside LL Gift & Gab Co. in McKenzie, TN: a gift hunt through antiques, collectibles and handmade crafts at 2388 Cedar Street — a local place for the perfect gift.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">What a visit looks like</p>
  <h1>Inside the shop</h1>
  <p class="lead">LL Gift &amp; Gab Co. is a gift hunt, not a catalog. Shelves of antiques and collectibles, handmade crafts beside them, and the aim the shop states plainly: a LOCAL place to get that perfect gift for that special person.</p>
</div></section>

<section class="detail">
  <div class="wrap dgrid">
    <article class="ditem">
      <h2>Antiques with a past</h2>
      <p>The shop came in the door with antiques on the shelves — reported by WBBJ-TV at opening. What arrives next is part of the fun of a new shop; the current shelves are worth a visit.</p>
    </article>
    <article class="ditem">
      <h2>Collectibles to hunt for</h2>
      <p>Collectors&rsquo; finds sit alongside the antiques. Poking around is the point — you never know what turns up at a shop this new.</p>
    </article>
    <article class="ditem">
      <h2>Handmade crafts</h2>
      <p>Handmade crafts round out the shelves — the one-of-a-kind gift that no chain shelf carries, kept company by the antiques and collectibles.</p>
    </article>
    <article class="ditem">
      <h2>Gift-first, all of it</h2>
      <p>&ldquo;That perfect gift for that special person&rdquo; is the shop&rsquo;s stated goal, from its own page. Bring an occasion and a budget and let the shelves work.</p>
    </article>
  </div>
  <div class="wrap cta-band">
    <p>Want to know what&rsquo;s on the shelves this week, or whether a gift idea is in stock?</p>
    <p class="cta-row"><a class="btn solid dark" href="{TEL}">Call the shop</a> <a class="btn line" href="/contact">Email instead</a></p>
  </div>
</section>
''' + FOOTER

def page_antiques():
    ld = ld_graph([
        ld_service("Antiques & collectibles", "/antiques-collectibles",
                   "Antiques & collectibles", "Antiques and collectibles at LL Gift & Gab Co., 2388 Cedar Street, McKenzie TN — reported by WBBJ-TV as core to the shop from its November 27, 2026 opening."),
        ld_webpage("Antiques & Collectibles — LL Gift & Gab Co., McKenzie TN", "/antiques-collectibles",
                   "Antiques and collectibles in McKenzie, Tennessee: LL Gift & Gab Co. at 2388 Cedar Street opened November 27, 2026 with antiques and collectibles on the shelves.",
                   entity=True, crumbs=True),
        ld_crumbs("/antiques-collectibles", [(SITE, "/"), ("Antiques & collectibles", "/antiques-collectibles")]),
    ])
    return head("Antiques & Collectibles — LL Gift & Gab Co., McKenzie TN", "/antiques-collectibles",
                "LL Gift & Gab Co. brings antiques and collectibles to McKenzie, Tennessee — 2388 Cedar Street, opened November 27, 2026. Call (731) 514-4698 about what's on the shelves.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">The opening-day shelves</p>
  <h1>Antiques &amp; collectibles</h1>
  <p class="lead">When WBBJ-TV covered the grand opening of LL Gift &amp; Gab Co., the story led with what the shop sells: antiques, collectibles, handmade crafts. This is the antiques-and-collectibles side of the shelves.</p>
</div></section>

<section class="detail">
  <div class="wrap dgrid">
    <article class="ditem">
      <h2>Pieces with a history</h2>
      <p>Antiques are objects that already lived a life before this shelf. What the shop has on hand right now changes as pieces sell and new finds arrive — that&rsquo;s how an antiques shelf works.</p>
    </article>
    <article class="ditem">
      <h2>The collectibles hunt</h2>
      <p>Collectibles reward the browser: you look, you turn things over, you find the one you&rsquo;ve been chasing. A shop that just opened in McKenzie has room to grow that hunt with the community around it.</p>
    </article>
    <article class="ditem">
      <h2>Seeing it in person</h2>
      <p>The shop is at {esc(ADDR1)}. Standing hours aren&rsquo;t published yet — call <a href="{TEL}">{PHONE_DISPLAY}</a> before driving over and the shop will tell you when it&rsquo;s open.</p>
    </article>
    <article class="ditem">
      <h2>Selling or appraising?</h2>
      <p>Have a collection to sell or a piece to ask about? Email <a href="{MAILTO}">{EMAIL}</a> or call <a href="{TEL}">{PHONE_DISPLAY}</a> — the shop answers from that inbox.</p>
    </article>
  </div>
  <div class="wrap cta-band">
    <p>Chasing a specific collectible, or want to talk about a piece?</p>
    <p class="cta-row"><a class="btn solid dark" href="{TEL}">Call the shop</a> <a class="btn line" href="/visit">Hours &amp; directions</a></p>
  </div>
</section>
''' + FOOTER

def page_crafts():
    ld = ld_graph([
        ld_service("Handmade crafts", "/handmade-crafts",
                   "Handmade crafts", "Handmade crafts at LL Gift & Gab Co., 2388 Cedar Street, McKenzie TN — reported by WBBJ-TV as core to the shop from its November 27, 2026 opening."),
        ld_webpage("Handmade Crafts — LL Gift & Gab Co., McKenzie TN", "/handmade-crafts",
                   "Handmade crafts in McKenzie, Tennessee: LL Gift & Gab Co. at 2388 Cedar Street carries handmade crafts beside its antiques and collectibles, opened November 27, 2026.",
                   entity=True, crumbs=True),
        ld_crumbs("/handmade-crafts", [(SITE, "/"), ("Handmade crafts", "/handmade-crafts")]),
    ])
    return head("Handmade Crafts — LL Gift & Gab Co., McKenzie TN", "/handmade-crafts",
                "Handmade crafts in McKenzie, Tennessee at LL Gift & Gab Co., 2388 Cedar Street — one-of-a-kind gifts beside antiques and collectibles. Call (731) 514-4698.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">One of a kind, by hand</p>
  <h1>Handmade crafts</h1>
  <p class="lead">The third leg of the shop, named right beside antiques and collectibles in WBBJ-TV&rsquo;s opening coverage: handmade crafts. Gifts that carry a maker&rsquo;s hands, not a factory&rsquo;s mold.</p>
</div></section>

<section class="detail">
  <div class="wrap dgrid">
    <article class="ditem">
      <h2>The gift that isn&rsquo;t on every shelf</h2>
      <p>Handmade means no two are identical — the reason to shop handmade when the person matters more than the errand. The shop&rsquo;s stated goal is exactly that gift: the perfect one, local.</p>
    </article>
    <article class="ditem">
      <h2>Makers, close to home</h2>
      <p>The shop&rsquo;s pitch is local through and through — a LOCAL place for the perfect gift. Handmade goods are where that promise shows up most plainly.</p>
    </article>
    <article class="ditem">
      <h2>Holiday-season timing</h2>
      <p>The shop opened November 27, 2026 — the Friday of Thanksgiving week. Handmade crafts were on the shelves straight into the biggest gifting week of the year.</p>
    </article>
    <article class="ditem">
      <h2>Ask what&rsquo;s on the shelves</h2>
      <p>New stock is exactly that: new. Call <a href="{TEL}">{PHONE_DISPLAY}</a> or email <a href="{MAILTO}">{EMAIL}</a> about handmade pieces — the shop answers from that inbox.</p>
    </article>
  </div>
  <div class="wrap cta-band">
    <p>Looking for a specific handmade gift, or want to see what came in this week?</p>
    <p class="cta-row"><a class="btn solid dark" href="{TEL}">Call the shop</a> <a class="btn line" href="/visit">Hours &amp; directions</a></p>
  </div>
</section>
''' + FOOTER

def page_visit():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_webpage("Visit — LL Gift & Gab Co., 2388 Cedar St, McKenzie TN", "/visit",
                   "LL Gift & Gab Co. at 2388 Cedar St., McKenzie, TN 38201. Grand opening November 27, 2026; standing hours not published yet — call (731) 514-4698 or email before visiting.",
                   entity=True, crumbs=True),
        ld_crumbs("/visit", [(SITE, "/"), ("Visit", "/visit")]),
    ])
    return head("Visit — LL Gift & Gab Co., 2388 Cedar St, McKenzie TN", "/visit",
                "Visit LL Gift & Gab Co.: 2388 Cedar St., McKenzie, TN 38201. Opened November 27, 2026. Hours not posted yet — call (731) 514-4698 or email llgiftgabco26@yahoo.com first.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Come see us</p>
  <h1>Visit the shop</h1>
  <p class="lead">LL Gift &amp; Gab Co. is at {esc(ADDR_FULL)}, in McKenzie — West Tennessee, Weakley County. The shop opened Friday, November 27, 2026, with a dedication from the Weakley Chamber of Commerce and the Chamber of Commerce and Industrial Development Board of McKenzie.</p>
</div></section>

<section class="visit">
  <div class="wrap vgrid">
    <div class="vinfo">
      <h2>Hours</h2>
      <p class="note-h">Standing open hours haven&rsquo;t been published yet — the shop is new this week. Call <a href="{TEL}">{PHONE_DISPLAY}</a>, email <a href="{MAILTO}">{EMAIL}</a>, or check the shop&rsquo;s <a href="{FB}">Facebook page</a> before driving over.</p>
      <h2>Find the door</h2>
      <address class="big">{esc(ADDR_FULL)}<br><a href="{TEL}">{PHONE_DISPLAY}</a><br><a href="{MAILTO}">{EMAIL}</a></address>
      <p class="cta-row"><a class="btn solid dark" href="{TEL}">Call the shop</a> <a class="btn line" href="/contact">Contact form</a></p>
      <h2>&ldquo;Come see us&rdquo;</h2>
      <p>Owner Leah Sawyers told WBBJ-TV the shop &ldquo;{esc(OWNER_Q)}&rdquo; since the doors opened — and her invitation, quoted in the same story, was simply &ldquo;Come see us.&rdquo; The shop&rsquo;s answer to why anyone should drive over for a gift: it&rsquo;s local, and it&rsquo;s full of things you didn&rsquo;t expect to find.</p>
    </div>
    {MAPBLOCK("m-visit", 460)}
  </div>
</section>
''' + FOOTER

def page_contact():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_webpage("Contact — LL Gift & Gab Co., McKenzie TN", "/contact",
                   "Contact LL Gift & Gab Co.: email llgiftgabco26@yahoo.com, call (731) 514-4698, use the form, or find the shop at 2388 Cedar St., McKenzie, TN 38201.",
                   entity=True, crumbs=True),
        ld_crumbs("/contact", [(SITE, "/"), ("Contact", "/contact")]),
    ])
    return head("Contact — LL Gift & Gab Co., McKenzie TN", "/contact",
                "Email llgiftgabco26@yahoo.com, call (731) 514-4698, or send a note through this form — stock questions, collections, gift requests all reach the same inbox. McKenzie, TN.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">One inbox, every question</p>
  <h1>Contact</h1>
  <p class="lead">Stock questions, a collection to talk about, a gift request — the form below and the shop&rsquo;s email reach the same inbox. Opening-week news posts land on the shop&rsquo;s <a href="{FB}">Facebook page</a> first.</p>
</div></section>

<section class="contact">
  <div class="wrap cgrid">
    <form class="cform" method="post" action="/contact">
      <div class="frow">
        <label for="f-name">Your name<input id="f-name" name="name" type="text" maxlength="120" required autocomplete="name"></label>
        <label for="f-phone">Phone (optional)<input id="f-phone" name="phone" type="tel" maxlength="40" autocomplete="tel"></label>
      </div>
      <label for="f-email">Email (optional)<input id="f-email" name="email" type="email" maxlength="160" autocomplete="email"></label>
      <label for="f-msg">Message<textarea id="f-msg" name="message" rows="5" maxlength="2000" required placeholder="Stock, a collectible you're hunting, a gift request — what's on your mind?"></textarea></label>
      <p><button class="btn solid dark wide" type="submit">Send to the shop</button></p>
      <p class="note">The shop answers from the same email listed here — {EMAIL}.</p>
    </form>
    <aside class="cinfo">
      <address class="big">{SITE}<br>{esc(ADDR_FULL)}<br><a href="{TEL}">{PHONE_DISPLAY}</a><br><a href="{MAILTO}">{EMAIL}</a></address>
      <p class="note-h">Standing hours aren&rsquo;t posted yet — the shop is new this week, so a call to {PHONE_DISPLAY} is the fastest way to time a visit.</p>
      {MAPBLOCK("m-contact", 300)}
    </aside>
  </div>
</section>
''' + FOOTER

def page_privacy():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_webpage("Privacy — LL Gift & Gab Co., McKenzie TN", "/privacy",
                   "How the LL Gift & Gab Co. contact form works: no analytics, no trackers, no third-party scripts.",
                   entity=True, crumbs=True),
        ld_crumbs("/privacy", [(SITE, "/"), ("Privacy", "/privacy")]),
    ])
    return head("Privacy — LL Gift & Gab Co., McKenzie TN", "/privacy",
                "LL Gift & Gab Co.'s website: no analytics, no cookies of its own, no third-party scripts — the contact form just sends a message to the shop.", ld) + f'''
<section class="pagehead"><div class="wrap">
  <p class="eyebrow">Short and honest</p>
  <h1>Privacy</h1>
</div></section>

<section class="legal">
  <div class="wrap">
    <h2>What this site does</h2>
    <p>This is the shop&rsquo;s own website: static pages, one contact form, and an embedded Google Map. It runs no analytics, no advertising trackers and no third-party scripts, and it sets no cookies of its own. The embedded map may set cookies under Google&rsquo;s own policy once you interact with it.</p>
    <h2>The contact form</h2>
    <p>What you type — name, phone, email, message — is delivered to {SITE}&rsquo;s inbox ({EMAIL}) for the sole purpose of answering you. It is not added to any list, sold, or shared. Ask and we&rsquo;ll confirm what we hold.</p>
    <h2>Questions</h2>
    <p>Write {EMAIL}, or find the shop at {esc(ADDR_FULL)} — the shop answers from the same inbox the form posts to.</p>
    <p class="note">Effective November 28, 2026. This page explains this website only; the shop&rsquo;s in-shop practices are the shop&rsquo;s business.</p>
  </div>
</section>
''' + FOOTER

def page_404():
    return head("Page not found — LL Gift & Gab Co.", "/404",
                "That page isn't here. Back to LL Gift & Gab Co.'s shop pages, visit or contact — antiques, collectibles and handmade crafts in McKenzie, TN.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">404</p>
  <h1>That one isn&rsquo;t on the shelf.</h1>
  <p class="lead">The page you asked for isn&rsquo;t here. Start over from somewhere it is:</p>
  <p class="cta-row"><a class="btn solid dark" href="/shop">Inside the shop</a> <a class="btn line" href="/visit">Visit</a> <a class="btn line" href="/contact">Contact</a></p>
</div></section>
''' + FOOTER

def page_thanks():
    return head("Message sent — LL Gift & Gab Co.", "/thanks",
                "Thanks — your message is on its way to LL Gift & Gab Co.'s inbox. Email is llgiftgabco26@yahoo.com.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow">Sent</p>
  <h1>Your note is on its way.</h1>
  <p class="lead">It lands in the shop&rsquo;s inbox — the same one at <a href="{MAILTO}">{EMAIL}</a> — and the answer comes back from there. For opening-week news, the shop posts first on <a href="{FB}">Facebook</a>.</p>
  <p class="cta-row"><a class="btn solid dark" href="/">Back to the shop</a> <a class="btn line" href="/shop">Inside the shop</a></p>
</div></section>
''' + FOOTER

# ---------------- stylesheet ----------------
CSS = r'''/* LL Gift & Gab Co. — ribbon & kraft: berry wrapping-paper hero with polka-dot confetti,
kraft-cream body, marigold ribbon arcs, sage find-band. Hand-rolled, no frameworks.
The confetti dots are layered radial gradients, no images. */
:root{
  --berry:#7a2f4d; --berry-deep:#571f38; --berry-hi:#9c3f63; --ink:#33271f;
  --paper:#f6efe1; --line:#e0d3bc; --marigold:#c9852b; --marigold-hi:#e5a95a;
  --sage:#4f5c3e; --sage-deep:#3c472f; --cream:#f6efe1; --dim:#e7d4df;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:ui-sans-serif,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
*{margin:0}
html{scroll-behavior:smooth}
body{font-family:var(--sans);color:var(--ink);background:var(--paper);line-height:1.55;font-size:17px}
h1,h2,h3,.brand,blockquote p{font-family:var(--serif);font-weight:700;line-height:1.12;letter-spacing:-.01em}
h1{font-size:clamp(2.1rem,5.2vw,3.4rem)}
h2{font-size:clamp(1.35rem,3vw,1.9rem)}
h3{font-size:1.15rem}
a{color:var(--berry)}
a:hover{color:var(--berry-hi)}
img{max-width:100%;height:auto}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}
html,body{overflow-x:clip}
.skip:focus{left:12px;top:12px;background:var(--berry);color:#fff;padding:8px 14px;border-radius:8px;z-index:9}
address{font-style:normal}

/* header */
header.site{position:sticky;top:0;z-index:8;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;padding:14px 24px;background:var(--berry-deep);border-bottom:1px solid rgba(246,239,225,.2)}
.brand{display:flex;align-items:center;gap:10px;color:var(--cream);text-decoration:none;font-size:1.18rem}
.brand em{font-style:normal;color:var(--marigold-hi)}
.brand .mark{flex:0 0 auto}
nav{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
nav a{color:#d9c2cd;text-decoration:none;font-weight:600;font-size:.95rem}
nav a:hover{color:#fff}
.btn{display:inline-block;border-radius:999px;padding:11px 22px;font-weight:700;font-size:.95rem;text-decoration:none;border:2px solid transparent;cursor:pointer}
.btn.solid{background:var(--marigold);color:#fff}
.btn.solid:hover{background:var(--marigold-hi);color:#fff}
.btn.solid.dark{background:var(--berry)}
.btn.solid.dark:hover{background:var(--berry-hi);color:#fff}
.btn.ghost{border-color:rgba(246,239,225,.55);color:var(--cream)}
.btn.ghost:hover{border-color:#fff;color:#fff}
.btn.line{border-color:var(--line);color:var(--ink)}
.btn.line:hover{border-color:var(--berry);color:var(--berry)}
.btn.call{background:var(--berry);color:#fff;padding:9px 18px}
.btn.call:hover{background:var(--berry-hi);color:#fff}
.btn.wide{width:100%;text-align:center;font-family:var(--sans)}

/* hero — berry wrapping paper with polka dots */
.wrap-band{position:relative;background:radial-gradient(rgba(246,239,225,.14) 3px, transparent 4px),radial-gradient(rgba(229,169,90,.13) 2.4px, transparent 3px),linear-gradient(180deg,var(--berry-deep) 0%,var(--berry) 100%);background-size:34px 34px,52px 52px,100% 100%;background-position:0 0,17px 26px,0 0;color:var(--cream);padding:74px 24px 96px}
.hero{max-width:880px;position:relative}
.gift-ghost{position:absolute;right:calc(24px - 2.5vw);top:14px;width:min(30vw,240px);height:auto;opacity:.2;pointer-events:none}
.eyebrow{font-family:var(--sans);text-transform:uppercase;letter-spacing:.16em;font-size:.78rem;font-weight:800;color:var(--marigold-hi);margin-bottom:14px}
.wrap-band h1{color:var(--cream);margin-bottom:18px}
.lead{font-size:1.13rem;max-width:36em;color:var(--dim)}
.wrap-band .lead a{color:var(--marigold-hi)}
.cta-row{display:flex;gap:14px;flex-wrap:wrap;margin-top:24px}
.openline{margin-top:26px;color:var(--dim);font-size:.95rem}
.hairline{display:block;width:100%;height:54px;margin-top:56px}

/* quote strip */
.strip{background:var(--paper);padding:60px 24px 26px}
.quote-grid{display:grid;grid-template-columns:minmax(340px,1.1fr) minmax(340px,1fr);gap:48px;align-items:start}
blockquote{border:0;border-top:3px solid var(--marigold);padding-top:22px}
blockquote p{font-size:clamp(1.3rem,2.6vw,1.7rem);font-family:var(--serif);line-height:1.35}
blockquote cite{display:block;margin-top:14px;font-style:normal;color:#6b5a49;font-size:.95rem}
.story h2{margin-bottom:14px}
.story p+p{margin-top:14px}

/* cards */
.cards{background:var(--paper);padding:42px 24px 54px}
.sec{margin-bottom:26px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}
.card{background:#fbf6ea;border:1px solid var(--line);border-top:3px solid var(--berry);border-radius:14px;padding:26px 24px;box-shadow:0 1px 0 rgba(51,39,31,.05)}
.card:nth-child(2){border-top-color:var(--marigold)}
.card:nth-child(3){border-top-color:var(--sage)}
.card h3 a{color:var(--ink);text-decoration:none}
.card h3 a:hover{color:var(--berry)}
.card p{margin-top:10px;color:#4a4035}
.card .more{margin-top:16px;font-weight:700}
.card .more a{text-decoration:none}

/* find-us band — sage */
.findus{background:linear-gradient(180deg,var(--sage),var(--sage-deep));color:#e9edde;padding:64px 24px}
.findus h2{color:#fff;margin-bottom:16px}
.findus p{color:#d5ddc4}
.find-grid{display:grid;grid-template-columns:minmax(320px,1fr) minmax(340px,1.15fr);gap:44px;align-items:center}
ul.hrs{list-style:none;padding:0;margin:0 0 20px}
ul.hrs li{display:flex;justify-content:space-between;gap:22px;padding:10px 16px;border-bottom:1px solid rgba(233,237,222,.35)}
.findus ul.hrs li:first-child{border-top:1px solid rgba(233,237,222,.35)}
ul.hrs span{font-weight:600}
ul.hrs b{font-family:var(--serif);font-weight:700}
.mapcell{width:100%;min-width:0}
.mapcell iframe{display:block;width:100%;min-height:280px}

/* faq */
.faq{background:var(--paper);padding:52px 24px 70px}
.faq-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.qa{background:#fbf6ea;border:1px solid var(--line);border-radius:12px;padding:22px}
.qa h3{color:var(--berry)}
.qa p{margin-top:10px;color:#4a4035}

/* inner page heads */
.pagehead{background:linear-gradient(180deg,var(--berry-deep),var(--berry));color:var(--cream);padding:56px 24px 44px;border-bottom:3px solid var(--marigold)}
.pagehead h1{color:var(--cream);margin-bottom:14px}
.pagehead .lead{color:var(--dim)}
.pagehead .lead a{color:var(--marigold-hi)}
.pagehead.slim{padding:64px 24px 56px;text-align:center}
.pagehead.slim .cta-row{justify-content:center}

/* detail pages */
.detail{padding:52px 24px 30px;background:var(--paper)}
.dgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:26px}
.ditem{background:#fbf6ea;border:1px solid var(--line);border-radius:14px;padding:26px 24px}
.ditem h2{font-size:1.3rem;border-bottom:2px solid var(--marigold);padding-bottom:10px;margin-bottom:12px}
.ditem p+p{margin-top:12px}
.cta-band{max-width:1080px;margin:34px auto 0;background:#f1e7d2;border:1px solid var(--line);border-radius:14px;padding:26px 28px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.cta-band p{margin:0;font-family:var(--serif);font-size:1.15rem}
.cta-band .cta-row{margin-top:0}
.detail .cta-band{margin-left:auto;margin-right:auto;padding-left:28px;padding-right:28px}

/* visit */
.visit{padding:52px 24px 64px;background:var(--paper)}
.vgrid{display:grid;grid-template-columns:minmax(320px,1fr) minmax(340px,1.15fr);gap:44px;align-items:start}
.vinfo h2{margin:22px 0 12px}
address.big{font-family:var(--serif);font-size:1.18rem;line-height:1.5;margin:10px 0 18px}
.note-h{color:#61533f;font-size:1rem;margin:8px 0 14px}

/* contact */
.contact{padding:52px 24px 64px;background:var(--paper)}
.cgrid{display:grid;grid-template-columns:minmax(320px,1.25fr) minmax(280px,.85fr);gap:44px;align-items:start}
.cform{background:#fbf6ea;border:1px solid var(--line);border-radius:14px;padding:30px 28px}
.cform label{display:flex;flex-direction:column;gap:6px;font-weight:700;font-size:.95rem;margin-bottom:16px}
.frow{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cform input,.cform textarea{font:inherit;font-weight:400;padding:11px 13px;border:1px solid var(--line);border-radius:9px;background:#fff;color:var(--ink);width:100%}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--berry);border-color:var(--berry)}
.cinfo .mapcell{margin-top:18px}

/* legal */
.legal{padding:48px 24px 64px;background:var(--paper)}
.legal h2{margin:24px 0 10px}
.legal p+p{margin-top:14px}
.legal .wrap{max-width:760px}

/* footer */
footer.site{background:var(--berry-deep);color:var(--dim);padding:48px 24px 40px;border-top:3px solid var(--marigold)}
.fwrap{max-width:1080px;margin:0 auto}
.fbrand{font-family:var(--serif);font-size:1.12rem;color:var(--cream);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.fnap{margin-top:14px}
.fhrs{margin-top:8px}
footer.site a{color:var(--marigold-hi);text-decoration:none}
footer.site a:hover{color:#fff;text-decoration:underline}
.footline{margin-top:20px;font-size:.85rem;color:#b194a2}

/* light secondary buttons on dark bands */
.findus .btn.line,.pagehead .btn.line{border-color:rgba(233,237,222,.55);color:#e9edde}
.findus .btn.line:hover,.pagehead .btn.line:hover{border-color:var(--marigold-hi);color:var(--marigold-hi)}
.pagehead .btn.line{border-color:rgba(233,237,222,.55)}

@media (max-width:900px){
  .quote-grid,.find-grid,.vgrid,.cgrid,.dgrid,.faq-grid{grid-template-columns:1fr}
  .gift-ghost{opacity:.12}
}
@media (max-width:640px){
  header.site{padding:12px 16px}
  nav{gap:14px}
  .wrap-band{padding:56px 16px 64px}
  .hairline{margin-top:36px}
  .cta-band{flex-direction:column;align-items:flex-start}
  .frow{grid-template-columns:1fr}
  .mapcell iframe{min-height:260px}
}
'''

def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_home(),
        "shop.html": page_shop(),
        "antiques-collectibles.html": page_antiques(),
        "handmade-crafts.html": page_crafts(),
        "visit.html": page_visit(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "404.html": page_404(),
        "thanks.html": page_thanks(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as f:
            f.write(doc)
        print("wrote", name, len(doc.encode()), "bytes")
    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    print("wrote style.css", len(CSS.encode()), "bytes")
    core = ["/", "/shop", "/antiques-collectibles", "/handmade-crafts", "/visit", "/contact", "/privacy"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{ORIGIN}{p}</loc><lastmod>2026-11-28</lastmod></url>\n" for p in core) + "</urlset>\n"
    open(os.path.join(PUBLIC, "sitemap.xml"), "w").write(sm)
    rb = f"""User-agent: *
Allow: /
Disallow: /thanks
Disallow: /open
Disallow: /healthz

Sitemap: {ORIGIN}/sitemap.xml
"""
    open(os.path.join(PUBLIC, "robots.txt"), "w").write(rb)
    fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#571f38"/><path d="M8 26h48v28H8z" fill="none" stroke="#f6efe1" stroke-width="3.4" stroke-linejoin="round"/><path d="M32 26v28" stroke="#c9852b" stroke-width="3.4"/><path d="M8 34h48" stroke="#f6efe1" stroke-width="3.4"/><path d="M32 26C25 10 10 16 21 24.5 25 27 29 26 32 26Z" fill="none" stroke="#c9852b" stroke-width="3" stroke-linejoin="round"/><path d="M32 26C39 10 54 16 43 24.5 39 27 35 26 32 26Z" fill="none" stroke="#c9852b" stroke-width="3" stroke-linejoin="round"/></svg>\n'''
    open(os.path.join(PUBLIC, "favicon.svg"), "w").write(fav)
    print("wrote sitemap.xml, robots.txt, favicon.svg")
    # phone/email truth re-assert at output time (bytes actually written to disk)
    idx = open(os.path.join(PUBLIC, "index.html"), encoding="utf-8").read()
    assert PHONE_DISPLAY in idx and ("tel:" + PHONE_TEL) in idx and EMAIL in idx, "contact bytes missing from index"
    print("contact bytes asserted in index.html:", PHONE_DISPLAY, EMAIL)

if __name__ == "__main__":
    main()
