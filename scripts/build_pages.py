#!/usr/bin/env python3
"""Generate the static concept site. Run from anywhere: python3 scripts/build_pages.py"""

import html
import posixpath
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
# Project-site origin. Sitemap locations use this; page links stay relative
# so the same files also work from a local server at the repo root.
PAGES_ORIGIN = "https://cryptonate2020.github.io/kelleher-concept"
_ROOT_ATTR = re.compile(r'\b(href|src|action)="(/[^"]*)"')


def root_to_relative(page_dir, url):
    """Turn a site-root path such as /about/ into a path relative to page_dir.

    Root-absolute URLs ignore <base href> and break on GitHub Pages project
    sites (https://cryptonate2020.github.io/kelleher-concept/).
    """
    if not url.startswith("/") or url.startswith("//"):
        return url
    path = url
    suffix = ""
    for sep in ("?", "#"):
        idx = path.find(sep)
        if idx != -1:
            suffix = path[idx:]
            path = path[:idx]
            break
    dest = "." if path in ("", "/") else path.strip("/")
    rel = posixpath.relpath(dest, page_dir or ".")
    if path.endswith("/") or path == "/":
        rel = "./" if rel == "." else rel + "/"
    return rel + suffix


def relativize_root_paths(html_text, page_rel):
    page_dir = posixpath.dirname(page_rel.replace("\\", "/"))

    def repl(match):
        attr, url = match.group(1), match.group(2)
        return f'{attr}="{root_to_relative(page_dir, url)}"'

    return _ROOT_ATTR.sub(repl, html_text)


PHONE_DISPLAY = "(941) 216-5238"
PHONE_TEL = "+19412165238"
EMAIL = "info@kelleherrenovations.com"
BBB = "https://www.bbb.org/us/fl/n-ft-myers/profile/finish-carpentry/kelleher-renovations-llc-0653-90439915"

RENO_KEYS = {"renovations", "kitchen", "bathroom", "whole", "spaces"}

NAV = [
    ("Renovations", "/renovations/", "renovations", [
        ("All renovations", "/renovations/"),
        ("Kitchens", "/renovations/kitchen/"),
        ("Bathrooms", "/renovations/bathroom/"),
        ("Whole home", "/renovations/whole-home/"),
        ("Closets, offices & garages", "/renovations/closets-offices-garage/"),
    ]),
    ("Handyman", "/handyman/", "handyman", None),
    ("Our Work", "/our-work/", "work", None),
    ("About", "/about/", "about", None),
    ("Service Area", "/service-area/", "area", None),
    ("Reviews", "/reviews/", "reviews", None),
]


def roof(light=False):
    stroke = "#f4ecdf" if light else "#164301"
    return (
        f'<svg class="roof" viewBox="0 0 74 16" aria-hidden="true">'
        f'<path d="M1 15 L37 2 L73 15" fill="none" stroke="{stroke}" stroke-width="2"/>'
        f"</svg>"
    )


def current(active, key):
    if active == key or (key == "renovations" and active in RENO_KEYS):
        return ' aria-current="page"'
    return ""


def nav_html(active):
    items = []
    for label, href, key, children in NAV:
        if children:
            subs = "".join(
                f'<li><a href="{href_}">{html.escape(text)}</a></li>'
                for text, href_ in children
            )
            items.append(
                f'<li class="has-sub"><a href="{href}"{current(active, key)}>{label}</a>'
                f'<ul class="submenu">{subs}</ul></li>'
            )
        else:
            items.append(
                f'<li><a href="{href}"{current(active, key)}>{label}</a></li>'
            )
    items.append(f'<li><a href="/contact/"{current(active, "contact")}>Contact</a></li>')
    return (
        '<nav id="site-nav" class="site-nav" aria-label="Primary">'
        '<div class="nav-top"><strong>Menu</strong>'
        '<button type="button" class="nav-toggle" data-nav-close>Close</button></div>'
        f'<ul class="nav-list">{"".join(items)}</ul>'
        '<a class="btn btn-primary nav-cta" href="/contact/">Get a Free Quote</a>'
        "</nav>"
    )


def header(active):
    return f"""<a class="skip" href="#content">Skip to content</a>
<header class="site-header">
  <div class="concept-bar"><strong>Concept preview</strong> Private redesign mockup. Forms on this site do not send anything.</div>
  <div class="wrap header-row">
    <a class="logo" href="/"><img src="/assets/brand/logo.png" alt="Kelleher Renovations" width="305" height="169"></a>
    <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav">Menu</button>
    {nav_html(active)}
    <a class="header-phone" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
    <a class="btn btn-primary header-cta" href="/contact/">Get a Free Quote</a>
  </div>
</header>"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      {roof(light=True)}
      <p class="footer-brand">Kelleher<br>Renovations</p>
      <p>Family-owned remodeling and handyman company in North Fort Myers. Licensed and insured. Florida CRC1329721.</p>
      <p class="socials">
        <a href="https://instagram.com/kelleherrenovations">Instagram</a>
        <a href="https://facebook.com/kelleherrenovations">Facebook</a>
        <span>@kelleherrenovations</span>
      </p>
    </div>
    <div>
      <h2>Visit</h2>
      <ul>
        <li><a href="/renovations/">Renovations</a></li>
        <li><a href="/handyman/">Handyman services</a></li>
        <li><a href="/our-work/">Our work</a></li>
        <li><a href="/about/">About the family</a></li>
        <li><a href="/service-area/">Service area</a></li>
        <li><a href="/reviews/">Reviews</a></li>
        <li><a href="/contact/">Free quote</a></li>
      </ul>
    </div>
    <div>
      <h2>Renovations</h2>
      <ul>
        <li><a href="/renovations/kitchen/">Kitchens</a></li>
        <li><a href="/renovations/bathroom/">Bathrooms</a></li>
        <li><a href="/renovations/whole-home/">Whole home</a></li>
        <li><a href="/renovations/closets-offices-garage/">Closets, offices, garages</a></li>
      </ul>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>North Fort Myers, Florida</li>
        <li><a href="{BBB}">BBB profile</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap legal">
    <p>Concept preview for a redesign pitch. Not the live website. Kelleher Renovations LLC. Certified Residential Contractor CRC1329721. A+ BBB rating. Home Depot preferred vendor through Pro Referral.</p>
  </div>
</footer>
<div class="sticky-actions">
  <p class="sticky-note">Concept preview</p>
  <a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call</a>
  <a class="btn btn-primary" href="/contact/">Free quote</a>
</div>"""


def size_of(src):
    path = ROOT / src.lstrip("/")
    with Image.open(path) as im:
        return im.size


def figure(src, alt, caption, stock=False, wide=False, eager=False):
    w, h = size_of(src)
    classes = "figure"
    if wide:
        classes += " wide"
    if stock:
        classes += " is-stock"
    comment = "<!-- STOCK image: see IMAGE_CREDITS.md -->" if stock else "<!-- Kelleher photo from kelleherrenovations.com -->"
    tag = '<span class="stock-tag">Stock photo</span>' if stock else ""
    loading = "eager" if eager else "lazy"
    fetch = ' fetchpriority="high"' if eager else ""
    return f"""{comment}
<figure class="{classes}">
  <div class="frame">
    <img src="{html.escape(src)}" alt="{html.escape(alt, quote=True)}" width="{w}" height="{h}" loading="{loading}" decoding="async"{fetch}>
    {tag}
  </div>
  <figcaption>{html.escape(caption)}</figcaption>
</figure>"""


def review():
    return """<article class="review-card">
  <p class="stamp">Placeholder: real customer review</p>
  <p class="muted">Empty on purpose. The live site publishes testimonials. This concept does not invent names, quotes, or star ratings.</p>
</article>"""


def fee_callout():
    return """<aside class="callout">
  <h2>How quotes work</h2>
  <p>Free quotes for most basic projects. A full-room renovation may need a consultation fee. That fee is credited to the final invoice after a contract is signed. Their current FAQ also says the fee is discussed before a more detailed estimate moves ahead.</p>
</aside>"""


def crumbs(items):
    parts = ['<nav class="crumbs" aria-label="Breadcrumb">', '<a href="/">Home</a>']
    for i, (label, href) in enumerate(items):
        parts.append("<span aria-hidden=\"true\">/</span>")
        if href and i < len(items) - 1:
            parts.append(f'<a href="{href}">{html.escape(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{html.escape(label)}</span>')
    parts.append("</nav>")
    return "".join(parts)


def quote_form():
    services = [
        "Kitchen renovation",
        "Bathroom renovation",
        "Multi-room / whole-home renovation",
        "Closet build",
        "Home office",
        "Garage conversion",
        "Painting",
        "Drywall",
        "Flooring",
        "Carpentry or trim",
        "Doors",
        "Tile or regrout",
        "Fixtures",
        "TV mounting",
        "Furniture assembly",
        "Appliance install support",
        "Deck or fence repair",
        "Gutters",
        "Pressure washing",
        "Shutters",
        "Maintenance check",
        "Something else",
    ]
    options = "".join(f'<option>{html.escape(s)}</option>' for s in services)
    return f"""<form class="form-card" data-concept-form action="#" method="post">
  <h2>Request a quote</h2>
  <p class="fine">This form is part of the concept preview. It does not send email, save a lead, or contact Kelleher Renovations.</p>
  <div class="form-grid two">
    <label>Name <input name="name" autocomplete="name" required></label>
    <label>Phone <input name="phone" type="tel" autocomplete="tel" required></label>
    <label>Email <input name="email" type="email" autocomplete="email" required></label>
    <label>City or town <input name="city" autocomplete="address-level2" placeholder="North Fort Myers"></label>
    <label>Project type
      <select name="type" required>
        <option value="">Choose one</option>
        <option>Renovation</option>
        <option>Handyman</option>
        <option>Not sure yet</option>
      </select>
    </label>
    <label>What do you need?
      <select name="service">
        <option value="">Optional</option>
        {options}
      </select>
    </label>
  </div>
  <div class="form-grid" style="margin-top:0.8rem">
    <label>About the project <textarea name="message" required></textarea></label>
  </div>
  <p class="fine">Most basic projects can start with a free quote. Full-room renovations may include a consultation fee, credited to the final invoice after the contract is signed.</p>
  <button class="btn btn-primary" type="submit">Get a Free Quote</button>
  <p class="form-status" data-form-status role="status" hidden></p>
</form>"""


def document(title, description, active, body, jsonld=None):
    ld = f'<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description, quote=True)}">
  <meta property="og:title" content="{html.escape(title, quote=True)}">
  <meta property="og:description" content="{html.escape(description, quote=True)}">
  <meta property="og:type" content="website">
  <link rel="icon" href="/assets/brand/favicon.png" type="image/png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,520;9..144,620&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/styles.css">
  {ld}
</head>
<body>
{header(active)}
<main id="content">
{body}
</main>
{footer()}
<script src="/js/site.js"></script>
</body>
</html>
"""


def write(rel, title, description, active, body, jsonld=None):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    text = relativize_root_paths(document(title, description, active, body, jsonld), rel)
    path.write_text(text, encoding="utf-8")
    print("wrote", rel)


def home():
    jsonld = """{
  "@context": "https://schema.org",
  "@type": "HomeAndConstructionBusiness",
  "name": "Kelleher Renovations LLC",
  "telephone": "+1-941-216-5238",
  "email": "info@kelleherrenovations.com",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "North Fort Myers",
    "addressRegion": "FL",
    "addressCountry": "US"
  },
  "areaServed": "Southwest Florida from Sarasota to Marco Island, with a Lee County focus",
  "sameAs": [
    "https://instagram.com/kelleherrenovations",
    "https://facebook.com/kelleherrenovations"
  ],
  "identifier": "CRC1329721"
}"""
    body = f"""
<section class="hero wrap">
  <div class="hero-copy">
    {roof()}
    <p class="eyebrow">North Fort Myers · Southwest Florida</p>
    <h1>Remodeling and handyman work, with family on the job.</h1>
    <p class="lede">Kelleher Renovations LLC is based in North Fort Myers and serves Southwest Florida from Sarasota to Marco Island, with a focus on Lee County. The aim is simple: do the work, and make you feel like family.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="/contact/">Get a Free Quote</a>
      <a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
    </div>
  </div>
  {figure("/assets/photos/bath-marble-vanity.jpg", "Double vanity and glass shower with marble-look walls", "Kelleher project photo · bathroom", eager=True, wide=True)}
</section>
<ul class="trust" aria-label="Credentials">
  <li><strong>CRC1329721</strong><span>Florida Certified Residential Contractor</span></li>
  <li><strong>Licensed &amp; insured</strong><span>Peace of mind on the paperwork</span></li>
  <li><strong><a href="{BBB}">BBB A+</a></strong><span>Better Business Bureau rating</span></li>
  <li><img src="/assets/brand/home-depot-pro-referral.png" alt="Home Depot Pro Referral" width="500" height="263"><small>Preferred vendor through Pro Referral</small></li>
</ul>
<section class="section wrap">
  <div class="section-head">
    <p class="eyebrow">Two ways in</p>
    <h2>A renovation, or the smaller job that has been waiting.</h2>
    <p class="lede">Both sit with the same family. Pick the path that matches the work.</p>
  </div>
  <div class="paths">
    <a class="path" href="/renovations/">
      {figure("/assets/photos/bath-led-vanity.jpg", "Long navy bathroom vanity with a freestanding tub", "Kelleher project photo")}
      <div>
        <p class="eyebrow">Path 01</p>
        <h3>Renovations</h3>
        <p>Kitchens, bathrooms, multi-room work, closet builds, home offices, and garage conversions.</p>
        <span class="go">See renovations</span>
      </div>
    </a>
    <a class="path" href="/handyman/">
      {figure("/assets/photos/trim-install.jpg", "A person installing wood door casing in a doorway", "Kelleher project photo")}
      <div>
        <p class="eyebrow">Path 02</p>
        <h3>Handyman services</h3>
        <p>Painting, drywall, flooring, carpentry, fixtures, doors, and the long list of repairs that keep a house livable.</p>
        <span class="go">See handyman work</span>
      </div>
    </a>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="section-head">
    <p class="eyebrow">From the gallery</p>
    <h2>Project photos already on their site.</h2>
    <p class="lede">These are Kelleher’s own photos. Captions describe what is in the frame. The current site does not attach a city or a client name.</p>
  </div>
  <div class="mosaic">
    {figure("/assets/photos/kitchen-sage.jpg", "Sage shaker kitchen with stainless appliances and a white island", "Kitchen", wide=True)}
    {figure("/assets/photos/closet-white.jpg", "White built-in closet with drawers, shelves, and hanging rods", "Closet build")}
    {figure("/assets/photos/outdoor-grill.jpg", "Stone outdoor kitchen with a stainless grill, hood, and cabinets", "Outdoor kitchen")}
    {figure("/assets/photos/wood-tv-wall.jpg", "Light wood slat wall with a chevron panel and a mounted television", "Carpentry and a mounted TV")}
    {figure("/assets/photos/deck.jpg", "Dark deck with steps, railings, and a Florida sky", "Deck")}
  </div>
  <p class="btn-row"><a class="btn btn-ghost" href="/our-work/">Open the gallery</a></p>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="split">
    {figure("/assets/photos/team.jpg", "Five people in matching Kelleher Renovations shirts in front of a stone wall", "Team photo from the current site")}
    <div>
      {roof()}
      <p class="eyebrow">The family</p>
      <h2>Sean and Christian Kelleher.</h2>
      <p>Sean is owner and CEO, with decades of construction experience. Christian is learning the work under Sean. The current site also lists Christian as supervisor. Together, the site says they bring 50+ years of combined experience.</p>
      <p class="btn-row"><a class="btn btn-primary" href="/about/">Read the family story</a></p>
    </div>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="section-head">
    <p class="eyebrow">How a job moves</p>
    <h2>Consult, plan, build, finish.</h2>
  </div>
  <ol class="steps">
    <li><h3>Consult</h3><p>Talk through the job. Most basic projects start with a free quote. Full-room renovations may include a consultation fee, credited after the contract is signed.</p></li>
    <li><h3>Plan</h3><p>Scope the work and the materials. Their site says they help sort permits when a project needs them, and guide material choices for Florida heat and humidity.</p></li>
    <li><h3>Build</h3><p>The crew does the work in the house. Sean and Christian stay close to the job.</p></li>
    <li><h3>Finish</h3><p>Walk the result. The current site says the team keeps the work area respected and cleaned up as the job goes.</p></li>
  </ol>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="split">
    <div>
      <p class="eyebrow">Where they work</p>
      <h2>Sarasota to Marco Island. Lee County at the center.</h2>
      <p>Home base is North Fort Myers. The published range covers Southwest Florida from Sarasota down to Marco Island, with the focus on Lee County.</p>
      <ul class="area-rail">
        <li>Sarasota</li>
        <li class="here">Lee County</li>
        <li>Marco Island</li>
      </ul>
      <p class="btn-row"><a class="btn btn-ghost" href="/service-area/">See the service area</a></p>
    </div>
    {figure("/assets/photos/deck.jpg", "A dark deck and steps in a Florida yard under a bright sky", "A Southwest Florida job site from their gallery")}
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="section-head">
    <p class="eyebrow">Reviews</p>
    <h2>Slots for real reviews. None are invented here.</h2>
    <p class="lede">The live site has a testimonials page. Those names and quotes are not copied into this concept.</p>
  </div>
  <div class="reviews">
    {review()}{review()}{review()}
  </div>
  <p class="btn-row"><a class="btn btn-ghost" href="/reviews/">Review page</a></p>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="quote-band">
    {roof(True)}
    <h2>Tell them what the house needs.</h2>
    <p>Call {PHONE_DISPLAY} or use the quote form. Nothing on this preview is delivered to the company.</p>
    <div class="btn-row">
      <a class="btn btn-cream" href="/contact/">Get a Free Quote</a>
      <a class="btn btn-ghost" style="color:#f4ecdf;border-color:rgba(244,236,223,.5)" href="tel:{PHONE_TEL}">Tap to call</a>
    </div>
  </div>
</section>
"""
    write(
        "index.html",
        "Kelleher Renovations LLC | Remodeling and Handyman in Southwest Florida",
        "Family-owned remodeling and handyman company in North Fort Myers, serving Southwest Florida from Sarasota to Marco Island. Licensed CRC1329721.",
        "home",
        body,
        jsonld,
    )


def renovations():
    body = f"""
<div class="wrap">{crumbs([("Renovations", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">Renovations</p>
    <h1>Rooms, and the houses around them.</h1>
    <p class="lede">Kelleher publishes four renovation paths: kitchens, bathrooms, multi-room work, and the built-ins that change how a house is used — closets, home offices, and garage conversions.</p>
    <div class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a></div>
  </div>
  {figure("/assets/photos/whole-home-arches.jpg", "A house interior in progress, with arched openings and the floor still open", "Kelleher project photo · multi-room work in progress", eager=True)}
</section>
<section class="section wrap">
  <div class="cards">
    <a class="path" href="/renovations/kitchen/">{figure("/assets/photos/kitchen-dark.jpg", "Dark wood kitchen cabinets and a light stone counter", "Kitchen")}<div><h3>Kitchens</h3><p>Kitchen renovations, plus fixture, tile, and appliance-install support they list alongside the remodel.</p><span class="go">Kitchen page</span></div></a>
    <a class="path" href="/renovations/bathroom/">{figure("/assets/photos/bath-navy-tub.jpg", "Navy double vanity, freestanding tub, and wood-look floor", "Bathroom")}<div><h3>Bathrooms</h3><p>Bathroom renovations, with tile, caulking, and fixtures in the same family’s toolkit.</p><span class="go">Bathroom page</span></div></a>
    <a class="path" href="/renovations/whole-home/">{figure("/assets/photos/flooring-room.jpg", "Empty room with wood-look flooring and white trim", "Whole home")}<div><h3>Whole home</h3><p>Multi-room renovations, flooring, and carpentry across more than one space.</p><span class="go">Whole-home page</span></div></a>
    <a class="path" href="/renovations/closets-offices-garage/">{figure("/assets/photos/closet-shelves.jpg", "Empty walk-in closet with white shelves and drawers", "Closets")}<div><h3>Closets, offices, garages</h3><p>Closet builds, home offices, and garage conversions.</p><span class="go">That page</span></div></a>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  {fee_callout()}
</section>
"""
    write(
        "renovations/index.html",
        "Renovations | Kelleher Renovations LLC",
        "Kitchen, bathroom, multi-room, closet, home office, and garage conversion work from Kelleher Renovations in Southwest Florida.",
        "renovations",
        body,
    )


def kitchen():
    body = f"""
<div class="wrap">{crumbs([("Renovations", "/renovations/"), ("Kitchens", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">Kitchen renovations</p>
    <h1>Kitchens, from the photos they already have.</h1>
    <p class="lede">Kitchen renovation is one of the services on the current site. The pictures on this page are from that gallery. They are not labeled there with a neighborhood or a price.</p>
  </div>
  {figure("/assets/photos/kitchen-sage.jpg", "Light sage kitchen with white counters and black appliances", "Kelleher project photo", eager=True)}
</section>
<section class="section wrap">
  <div class="photo-grid">
    {figure("/assets/photos/kitchen-dark.jpg", "Dark shaker cabinets meeting a light stone counter in a corner kitchen", "Kelleher project photo")}
    {figure("/assets/photos/kitchen-ovens.jpg", "Stacked stainless wall ovens set into light wood cabinets", "Kelleher project photo")}
    {figure("/assets/photos/kitchen-counter.jpg", "Speckled stone counter looking through to a kitchen with dark cabinets", "Kelleher project photo")}
    {figure("/assets/photos/appliance-microwave.jpg", "Black over-the-range microwave above a white range", "Appliance work from the gallery")}
  </div>
</section>
<section class="section wrap prose" style="padding-top:0">
  <div class="split">
    <div>
      <h2>What they say they handle around a kitchen.</h2>
      <p>Besides the renovation itself, the published handyman list includes fixture installation, tile repair and regrouting, caulking and sealing, and appliance installation support for non-licensed tasks such as connecting a dishwasher or microwave.</p>
      <p>A full-room kitchen may be one of the projects that needs a consultation fee. That fee is credited to the final invoice after a contract is signed. Most basic projects still start with a free quote.</p>
      <p><a href="/handyman/">Handyman services</a> sit next to this if the kitchen only needs a repair.</p>
      <div class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a></div>
    </div>
    {figure("/assets/photos/outdoor-shutters.jpg", "Outdoor kitchen with a stainless grill, shutters, and a stone counter", "Outdoor kitchen from the same gallery")}
  </div>
</section>
"""
    write(
        "renovations/kitchen/index.html",
        "Kitchen Renovations | Kelleher Renovations LLC",
        "Kitchen renovation photos and related fixture, tile, and appliance work from Kelleher Renovations in Southwest Florida.",
        "kitchen",
        body,
    )


def bathroom():
    body = f"""
<div class="wrap">{crumbs([("Renovations", "/renovations/"), ("Bathrooms", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">Bathroom renovations</p>
    <h1>Bathrooms with the finish work in the photos.</h1>
    <p class="lede">Bathroom renovation is a published service. Tile repair, regrouting, caulking, painting, and fixture installation are on the handyman list that often travels with it.</p>
  </div>
  {figure("/assets/photos/bath-led-vanity.jpg", "Long navy vanity, lit mirrors, and a freestanding tub", "Kelleher project photo", eager=True)}
</section>
<section class="section wrap">
  <div class="photo-grid">
    {figure("/assets/photos/bath-marble-vanity.jpg", "White double vanity and a glass shower lined in marble-look tile", "Kelleher project photo")}
    {figure("/assets/photos/bath-navy-double.jpg", "Navy double vanity, marble-look wall tile, and a white six-panel door", "Kelleher project photo")}
    {figure("/assets/photos/bath-shower-marble.jpg", "Marble-look shower with a handheld head and two recessed niches", "Kelleher project photo")}
    {figure("/assets/photos/bath-glass-shower.jpg", "Glass shower enclosure beside a toilet in a compact bathroom", "Kelleher project photo")}
    {figure("/assets/photos/bath-navy-tub.jpg", "Navy vanity, freestanding tub, and a doorway into a tiled shower", "Kelleher project photo")}
    {figure("/assets/photos/bath-tub-surround.jpg", "Bathroom with a tub and shower surround, a single vanity, and gray flooring", "Kelleher project photo")}
  </div>
  <div class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a><a class="btn btn-ghost" href="/our-work/">More project photos</a></div>
</section>
"""
    write(
        "renovations/bathroom/index.html",
        "Bathroom Renovations | Kelleher Renovations LLC",
        "Bathroom renovation photos from Kelleher Renovations, a licensed remodeler based in North Fort Myers.",
        "bathroom",
        body,
    )


def whole():
    body = f"""
<div class="wrap">{crumbs([("Renovations", "/renovations/"), ("Whole home", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">Multi-room and whole-home</p>
    <h1>When the work crosses more than one room.</h1>
    <p class="lede">The current site lists multi-room home renovation, along with flooring and carpentry. Photos below are from their gallery, including rooms still in progress.</p>
  </div>
  {figure("/assets/photos/whole-home-arches.jpg", "Arched doorways in a house with the floor unfinished and coverings on the walls", "In progress, from the Kelleher gallery", eager=True)}
</section>
<section class="section wrap">
  <div class="photo-grid">
    {figure("/assets/photos/flooring-room.jpg", "Open room finished with wood-look flooring and white baseboard", "Flooring from the gallery")}
    {figure("/assets/photos/flooring-install.jpg", "A person installing wood-look flooring while the walls are taped", "Flooring in progress")}
    {figure("/assets/photos/outdoor-fireplace.jpg", "Covered patio with a stacked-stone fireplace, television, and wood ceiling", "Covered outdoor living space")}
    {figure("/assets/photos/outdoor-kitchen.jpg", "Stone outdoor kitchen with grill, sink, and stainless cabinets", "Outdoor kitchen")}
  </div>
</section>
<section class="section wrap prose" style="padding-top:0">
  <div class="service-groups">
    <article>
      <h2>What the current site adds</h2>
      <p>Many Southwest Florida projects need permits, especially when plumbing, electrical, structure, or an addition is involved. Kelleher’s FAQ says they help determine which permits are needed and handle that process.</p>
      <p>The same FAQ says they recommend materials that can live with Florida heat, humidity, and storms, and that they can help coordinate insurance-related repairs, including storm damage, when that applies.</p>
    </article>
    <article>
      {fee_callout()}
      <p class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a></p>
    </article>
  </div>
</section>
"""
    write(
        "renovations/whole-home/index.html",
        "Multi-Room and Whole-Home Renovations | Kelleher Renovations LLC",
        "Multi-room renovations, flooring, and carpentry from Kelleher Renovations in Lee County and Southwest Florida.",
        "whole",
        body,
    )


def spaces():
    body = f"""
<div class="wrap">{crumbs([("Renovations", "/renovations/"), ("Closets, offices & garages", None)])}</div>
<section class="page-hero wrap">
  <div>
    {roof()}
    <p class="eyebrow">Closets, offices, garages</p>
    <h1>The rooms that make the rest of the house work.</h1>
    <p class="lede">Closet builds, home offices, and garage conversions are on the published renovation list. The closet photos are theirs. The office photo is marked stock. The garage frame is empty until a real project photo is added.</p>
  </div>
</section>
<section class="section wrap" id="closets">
  <div class="section-head"><h2>Closet builds</h2><p>Two closet interiors from the current gallery.</p></div>
  <div class="photo-grid">
    {figure("/assets/photos/closet-white.jpg", "White closet system with drawers, double hanging, and open shelves", "Kelleher project photo")}
    {figure("/assets/photos/closet-shelves.jpg", "Narrow walk-in closet with white shelves and a bank of drawers", "Kelleher project photo")}
  </div>
</section>
<section class="section wrap" id="home-offices" style="padding-top:0">
  <div class="split">
    <div class="prose">
      <h2>Home offices</h2>
      <p>Home offices are listed as a renovation they take on. The current public gallery did not include a photo that clearly shows a finished home office, so this frame is a stand-in.</p>
      <p><a href="/contact/">Ask for a quote</a> if an office is the project.</p>
    </div>
    {figure("/assets/stock/home-office.jpg", "A bright desk and chair beside a bookshelf, used as a stand-in", "Stock photo — replace with a Kelleher project.", stock=True)}
  </div>
</section>
<section class="section wrap" id="garage-conversions" style="padding-top:0">
  <div class="split">
    <figure>
      <div class="ph-frame" role="img" aria-label="Placeholder: real project photo">Placeholder: real project photo</div>
      <figcaption>No garage-conversion photo was in the public gallery, and a borrowed photo that was clearly a garage was not found. This frame stays empty.</figcaption>
    </figure>
    <div class="prose">
      <h2>Garage conversions</h2>
      <p>Garage conversions are on the service list. The public gallery did not include one, so this concept does not pretend a living room or an auto shop is that work.</p>
      <p>Carpentry, flooring, drywall, and painting — all on the handyman list — are the kinds of tasks that show up inside a conversion.</p>
      <div class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a></div>
    </div>
  </div>
</section>
"""
    write(
        "renovations/closets-offices-garage/index.html",
        "Closets, Home Offices, and Garage Conversions | Kelleher Renovations LLC",
        "Closet builds, home offices, and garage conversions from Kelleher Renovations. Closet photos are theirs; office and garage images are labeled stock.",
        "spaces",
        body,
    )


def handyman():
    groups = [
        ("Surfaces", [
            "Painting and touch-ups",
            "Drywall repair: holes, cracks, and panels",
            "Tile repair and regrouting",
            "Caulking and sealing in bathrooms, kitchens, and at windows",
            "Flooring",
        ]),
        ("Wood, doors, and shutters", [
            "Carpentry and trim: baseboards, shelves, and small builds",
            "Door repairs: alignment, hinges, locks, and weatherstripping",
            "Shutters",
        ]),
        ("Fixtures and installs", [
            "Fixtures: lights, fans, faucets, and hardware",
            "TV mounting",
            "Furniture assembly",
            "Appliance installation support for non-licensed tasks, such as connecting a dishwasher or microwave",
        ]),
        ("Outside and upkeep", [
            "Gutter cleaning and minor gutter repairs",
            "Pressure washing",
            "Deck and fence repairs",
            "Home maintenance checks: filters, smoke detectors, and general upkeep",
        ]),
    ]
    cards = []
    for title, items in groups:
        lis = "".join(f"<li>{html.escape(item)}</li>" for item in items)
        cards.append(f"<article><h3>{html.escape(title)}</h3><ul>{lis}</ul></article>")
    body = f"""
<div class="wrap">{crumbs([("Handyman services", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">Handyman services</p>
    <h1>The repairs that do not need a whole remodel.</h1>
    <p class="lede">Kelleher’s handyman work is built to make home repairs fast, simple, and less stressful. Most basic projects can start with a free quote. The list below is the one they publish, not an expanded menu.</p>
    <div class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a><a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
  </div>
  {figure("/assets/photos/paint-prep.jpg", "A person on a ladder beside blue painter's tape on a wall and ceiling", "Prep from the Kelleher gallery", eager=True)}
</section>
<section class="section wrap">
  <div class="service-groups">{"".join(cards)}</div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="section-head">
    <h2>Job-site photos from their gallery.</h2>
    <p class="lede">These show the kind of work on the list. They are not before-and-after pairs.</p>
  </div>
  <div class="photo-grid">
    {figure("/assets/photos/drywall-sanding.jpg", "A person sanding a patched ceiling", "Drywall")}
    {figure("/assets/photos/flooring-install.jpg", "Wood-look flooring going down in a taped room", "Flooring")}
    {figure("/assets/photos/christian-working.jpg", "A person in glasses and a dust mask drilling under a structure", "Carpentry. The current site files this photo as Christian working.")}
    {figure("/assets/photos/wood-tv-wall.jpg", "Wood slat feature wall with a mounted television and soundbar", "Carpentry and TV mounting")}
    {figure("/assets/photos/deck.jpg", "Dark deck, steps, and railings in a Florida yard", "Deck")}
    {figure("/assets/photos/appliance-microwave.jpg", "Over-the-range microwave installed above a range", "Appliance install support")}
  </div>
</section>
<section class="section wrap prose" style="padding-top:0">
  <div class="callout">
    <h2>They are a Home Depot preferred vendor through Pro Referral.</h2>
    <p>That line is on the current site, next to the handyman offer. The license on the work is Florida Certified Residential Contractor CRC1329721, and the company is licensed and insured.</p>
    <p><a href="/renovations/">Renovations</a> are the other door if the repair turns into a full room.</p>
  </div>
</section>
"""
    write(
        "handyman/index.html",
        "Handyman Services | Kelleher Renovations LLC",
        "Painting, drywall, flooring, carpentry, fixtures, doors, and other handyman work from Kelleher Renovations in Southwest Florida.",
        "handyman",
        body,
    )


def work():
    items = [
        ("/assets/photos/kitchen-sage.jpg", "Sage kitchen with an island and black appliances", "Kitchen"),
        ("/assets/photos/kitchen-dark.jpg", "Dark cabinets and a light stone counter", "Kitchen"),
        ("/assets/photos/kitchen-ovens.jpg", "Stacked wall ovens in light wood cabinetry", "Kitchen"),
        ("/assets/photos/bath-marble-vanity.jpg", "White double vanity and marble-look shower", "Bathroom"),
        ("/assets/photos/bath-navy-tub.jpg", "Navy vanity and freestanding tub", "Bathroom"),
        ("/assets/photos/bath-shower-marble.jpg", "Marble-look shower with niches", "Bathroom"),
        ("/assets/photos/bath-led-vanity.jpg", "Long lit vanity in a bathroom", "Bathroom"),
        ("/assets/photos/closet-white.jpg", "White built-in closet", "Closet"),
        ("/assets/photos/closet-shelves.jpg", "Walk-in closet with shelves and drawers", "Closet"),
        ("/assets/photos/outdoor-grill.jpg", "Stone outdoor kitchen and grill", "Outdoor kitchen"),
        ("/assets/photos/outdoor-kitchen.jpg", "Outdoor kitchen with sink and stone surround", "Outdoor kitchen"),
        ("/assets/photos/outdoor-fireplace.jpg", "Stone fireplace and television on a covered patio", "Covered patio"),
        ("/assets/photos/wood-tv-wall.jpg", "Wood feature wall and mounted television", "Carpentry"),
        ("/assets/photos/deck.jpg", "Deck with steps and railings", "Deck"),
        ("/assets/photos/flooring-room.jpg", "Room with new wood-look flooring", "Flooring"),
        ("/assets/photos/whole-home-arches.jpg", "Multi-room interior still in progress", "In progress"),
        ("/assets/photos/trim-install.jpg", "Door casing being installed", "Trim"),
        ("/assets/photos/paint-prep.jpg", "Walls taped and prepped", "In progress"),
    ]
    grid = "".join(figure(src, alt, cap) for src, alt, cap in items)
    body = f"""
<div class="wrap">{crumbs([("Our work", None)])}</div>
<section class="page-hero wrap">
  <div>
    {roof()}
    <p class="eyebrow">Gallery</p>
    <h1>Work from the current Kelleher gallery.</h1>
    <p class="lede">Every photo in this grid was downloaded from kelleherrenovations.com. Captions say what is visible. The source gallery does not publish a city, a client, or a paired before-and-after for these frames. Social posts with jokes, memes, and personal snapshots were left out of this concept.</p>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="photo-grid">{grid}</div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="section-head">
    <h2>Before and after</h2>
    <p>No labeled pair was available, so these frames stay empty.</p>
  </div>
  <div class="ph-pair">
    <figure>
      <div class="ph-frame" role="img" aria-label="Placeholder: real project photo">Placeholder: real project photo</div>
      <figcaption>Before</figcaption>
    </figure>
    <figure>
      <div class="ph-frame" role="img" aria-label="Placeholder: real project photo">Placeholder: real project photo</div>
      <figcaption>After</figcaption>
    </figure>
  </div>
</section>
"""
    write(
        "our-work/index.html",
        "Our Work | Kelleher Renovations LLC",
        "Project photos from Kelleher Renovations’ own gallery: kitchens, bathrooms, closets, outdoor work, and jobs in progress.",
        "work",
        body,
    )


def about():
    body = f"""
<div class="wrap">{crumbs([("About", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">About the family</p>
    <h1>A North Fort Myers family business.</h1>
    <p class="lede">What started as weekend projects for friends and family became Kelleher Renovations under Sean Kelleher. The company’s own line is that the work should make you feel like family.</p>
  </div>
  {figure("/assets/photos/team.jpg", "The Kelleher Renovations team in matching shirts against a stone wall", "Team photo from the current site. Faces are not labeled there.", eager=True)}
</section>
<section class="section wrap">
  <blockquote class="pull">
    <p>Make you feel like family.</p>
    <footer>The feeling the current site says they are aiming for.</footer>
  </blockquote>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="bios">
    <article class="bio">
      <h2>Sean Kelleher</h2>
      <p class="role">Owner / CEO</p>
      <p>Sean grew up in Bonita Springs. He worked in customer service and as an entrepreneur from a young age, then in construction, where he has stayed. For nine years he looked after day-to-day upkeep at FCCFM. He is a father of three. He brings decades of construction experience to the company.</p>
    </article>
    <article class="bio">
      <h2>Christian Kelleher</h2>
      <p class="role">Learning the trade under Sean</p>
      <p>Christian works with Sean and is learning the work under him. The current site lists him as supervisor and describes a focus on carpentry and custom projects. He grew up in the area. Sean and Christian together are credited on the site with 50+ years of combined experience.</p>
    </article>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="split">
    {figure("/assets/photos/christian-working.jpg", "A worker with glasses and a dust mask using a drill under a structure", "Filed on the current site as Christian working.")}
    {figure("/assets/photos/family-four.jpg", "Four people in Kelleher shirts outdoors", "Another family photo from the current site, without names on the photo.")}
  </div>
</section>
<section class="section wrap prose" style="padding-top:0">
  <div class="service-groups">
    <article>
      <h2>Also on the current about page</h2>
      <p>Ashley Kelleher is listed as office admin and is studying business management at Florida Southwestern State College.</p>
      <p>River Kelleher is listed in a human-resources role, written in the same playful family tone. Cleopatra — Cleo — is introduced there as the family dog.</p>
      <p>This concept does not add anyone the about page does not name.</p>
    </article>
    <article>
      <h2>Licensed, and local</h2>
      <p>Florida Certified Residential Contractor, license CRC1329721. Licensed and insured. A+ with the Better Business Bureau. Home Depot preferred vendor through Pro Referral. Based in North Fort Myers, serving the surrounding Lee County area and Southwest Florida from Sarasota to Marco Island.</p>
      <p class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a></p>
    </article>
  </div>
</section>
"""
    write(
        "about/index.html",
        "About the Family | Kelleher Renovations LLC",
        "Sean Kelleher, owner and CEO, and Christian Kelleher. A family remodeling company in North Fort Myers with 50+ years of combined experience.",
        "about",
        body,
    )


def area():
    lee = ["North Fort Myers", "Cape Coral", "Fort Myers", "Fort Myers Beach", "Sanibel", "Estero", "Bonita Springs", "Lehigh Acres"]
    towns = "".join(f"<li>{html.escape(t)}</li>" for t in lee)
    body = f"""
<div class="wrap">{crumbs([("Service area", None)])}</div>
<section class="page-hero with-photo wrap">
  <div>
    {roof()}
    <p class="eyebrow">Service area</p>
    <h1>From Sarasota to Marco Island.</h1>
    <p class="lede">Kelleher Renovations is based in North Fort Myers. The current site says they serve Southwest Florida from Sarasota to Marco Island, with the day-to-day focus on Lee County and the surrounding area.</p>
    <div class="btn-row"><a class="btn btn-primary" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="/contact/">Get a Free Quote</a></div>
  </div>
  {figure("/assets/photos/deck.jpg", "Florida yard with a deck, palms, and a bright sky", "A job site from their gallery, in Southwest Florida", eager=True)}
</section>
<section class="section wrap">
  <h2>The published range</h2>
  <ul class="area-rail" aria-label="Published service range">
    <li>Sarasota</li>
    <li>Charlotte County, in between</li>
    <li class="here">Lee County · home base</li>
    <li>Collier County, in between</li>
    <li>Marco Island</li>
  </ul>
  <p class="fine" style="margin-top:1rem">The coast between those endpoints is the range they state. This concept does not claim a finished project in every town along it.</p>
</section>
<section class="section wrap" style="padding-top:0">
  <h2>Lee County, the focus they name</h2>
  <p>These are communities inside Lee County, shown as geography for that focus. The current site does not publish a town-by-town project list.</p>
  <ul class="towns">{towns}</ul>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="quote-band">
    <h2>North Fort Myers is home.</h2>
    <p>No street address is published in the pages this concept used. The phone and email are.</p>
    <p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>
"""
    write(
        "service-area/index.html",
        "Service Area | Kelleher Renovations LLC",
        "Kelleher Renovations is based in North Fort Myers and serves Southwest Florida from Sarasota to Marco Island, with a Lee County focus.",
        "area",
        body,
    )


def reviews():
    cards = "".join(review() for _ in range(6))
    body = f"""
<div class="wrap">{crumbs([("Reviews", None)])}</div>
<section class="page-hero wrap">
  <div>
    {roof()}
    <p class="eyebrow">Reviews</p>
    <h1>Real reviews belong here. None are written in.</h1>
    <p class="lede">The live Kelleher site has a testimonials page with named customers. This concept leaves the cards blank so a pitch does not invent quotes, names, or a star average. When the owners pick which reviews to feature, these slots are the place.</p>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="reviews">{cards}</div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="callout prose">
    <h2>What is verified, without a score.</h2>
    <p>A+ with the Better Business Bureau. <a href="{BBB}">Their BBB profile</a> is linked from the current site. This page does not add a review count or a star rating on top of that.</p>
    <p class="btn-row"><a class="btn btn-primary" href="/contact/">Get a Free Quote</a></p>
  </div>
</section>
"""
    write(
        "reviews/index.html",
        "Reviews | Kelleher Renovations LLC",
        "Placeholder review cards for Kelleher Renovations. No customer names or quotes are invented in this concept.",
        "reviews",
        body,
    )


def contact():
    body = f"""
<div class="wrap">{crumbs([("Free quote", None)])}</div>
<section class="page-hero wrap">
  <div>
    {roof()}
    <p class="eyebrow">Contact</p>
    <h1>Get a free quote.</h1>
    <p class="lede">They appreciate the chance to work with you. Call, email, or use the form — on this preview, the form stops on the page.</p>
  </div>
</section>
<section class="section wrap" style="padding-top:0">
  <div class="contact-layout">
    <div>
      <div class="contact-points">
        <a href="tel:{PHONE_TEL}"><span>Phone</span><strong>{PHONE_DISPLAY}</strong></a>
        <a href="mailto:{EMAIL}"><span>Email</span><strong>{EMAIL}</strong></a>
        <a href="https://instagram.com/kelleherrenovations"><span>Instagram</span><strong>@kelleherrenovations</strong></a>
        <a href="https://facebook.com/kelleherrenovations"><span>Facebook</span><strong>facebook.com/kelleherrenovations</strong></a>
      </div>
      {fee_callout()}
      <p class="fine">No street address or business hours were taken from the pages used for this concept, so none are shown.</p>
    </div>
    {quote_form()}
  </div>
</section>
<section class="section wrap faq" style="padding-top:0">
  <h2>Questions they already answer</h2>
  <details>
    <summary>Do you give free estimates?</summary>
    <p>Free quotes for most basic projects. A full-room renovation may need a consultation fee, credited to the final invoice once a contract is signed. The current FAQ says that fee is discussed before a more specialized estimate goes forward.</p>
  </details>
  <details>
    <summary>Are you licensed and insured?</summary>
    <p>Yes. Florida Certified Residential Contractor, license CRC1329721. The company states that it is licensed and insured.</p>
  </details>
  <details>
    <summary>Do you take small jobs?</summary>
    <p>Yes. Handyman repairs and maintenance sit alongside full remodels. One team for both is how the current site describes it.</p>
  </details>
  <details>
    <summary>What about permits?</summary>
    <p>Their FAQ says many Southwest Florida projects need permits, especially for plumbing, electrical, structural changes, or additions, and that they help determine what is required and handle the permitting.</p>
  </details>
  <details>
    <summary>Can you help with insurance-related repairs?</summary>
    <p>The current site says yes when a project involves storm damage or necessary repairs: they can guide the repair and coordinate with insurance when that applies.</p>
  </details>
</section>
"""
    write(
        "contact/index.html",
        "Free Quote | Kelleher Renovations LLC",
        "Call (941) 216-5238 or request a quote from Kelleher Renovations in North Fort Myers. This concept form does not submit.",
        "contact",
        body,
    )


def sitemap(urls):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url in urls:
        loc = PAGES_ORIGIN + ("/" if url == "/" else url)
        lines.append(f"  <url><loc>{loc}</loc></url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nDisallow: /\n",
        encoding="utf-8",
    )


def main():
    home()
    renovations()
    kitchen()
    bathroom()
    whole()
    spaces()
    handyman()
    work()
    about()
    area()
    reviews()
    contact()
    pages = [
        "/",
        "/renovations/",
        "/renovations/kitchen/",
        "/renovations/bathroom/",
        "/renovations/whole-home/",
        "/renovations/closets-offices-garage/",
        "/handyman/",
        "/our-work/",
        "/about/",
        "/service-area/",
        "/reviews/",
        "/contact/",
    ]
    sitemap(pages)
    print("pages", len(pages))


if __name__ == "__main__":
    main()
