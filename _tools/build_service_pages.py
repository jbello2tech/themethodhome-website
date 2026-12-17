#!/usr/bin/env python3
"""Generate the service pages (closets, pantry, kitchen, bathroom, wardrobe, whole-home).

Run from the repo root:  python3 _tools/build_service_pages.py
The _tools folder starts with an underscore, so GitHub Pages (Jekyll) does not publish it.
Rules: no prices, no em dashes, house finishes are oak, walnut, matte black and brass.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://themethodhome.com"
CSS_V = "19"
JS_V = "13"

CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M4 7l8 6 8-6"/></svg>'
SMS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'

# slug, short name (footer/cross-links), form space value, one-line blurb
SERVICES = [
    ("custom-closet-systems", "Closet systems", "Closet", "Walk-ins and reach-ins with shelves, drawers and hanging sized to your clothes."),
    ("pantry-organization", "Pantry organization", "Pantry", "Labeled zones, clear canisters and pull-outs, so nothing gets lost in the back."),
    ("kitchen-organization", "Kitchen organization", "Kitchen", "Drawer dividers, cabinet pull-outs and a layout based on how you cook."),
    ("bathroom-organization", "Bathroom organization", "Bathroom", "Vanity drawers, linen shelves and under-sink storage that clear the counter."),
    ("wardrobe-editing", "Wardrobe editing", "Wardrobe editing", "We help you decide what stays, then sort everything by category and season."),
    ("whole-home-organization", "Whole-home organization", "Whole-home project", "Garages, laundry rooms, offices and playrooms on one plan."),
]

SHARED_FAQ = [
    ("How much does it cost?", "It depends on the size of the space and the finishes you pick. After a free walkthrough you get one fixed price before any work starts."),
    ("Where do you work?", "New York City (Manhattan, Brooklyn, Queens and nearby) and Orlando, FL (including Winter Park, Lake Nona, Dr. Phillips and Windermere). If you're close by and don't see your area, ask."),
]

PAGES = {
    "custom-closet-systems": dict(
        title="Custom Closet Systems in NYC &amp; Orlando, FL | The Method Home",
        desc="Custom walk-in and reach-in closet systems in New York City and Orlando, FL. Shelves, drawers and hanging sized to your wardrobe. Free walkthrough, fixed quote.",
        crumb="Closet systems",
        h1="Custom closets, <i>sized to what you own.</i>",
        lede="Walk-ins, reach-ins and kids' closets with shelves, drawers and hanging space measured to your clothes, then built and installed by our own team.",
        inc_title="What goes into a Method Home closet.",
        inc_intro="We start by counting what you hang, fold and stack. The design comes from that, not from a catalog.",
        inc=[
            ("Walk-in closets", "One rod and one shelf wastes most of a walk-in. We turn it into long and double hanging, drawers, shoe shelves and a spot for bags."),
            ("Reach-in closets", "Small closets gain the most. Double hanging, shelves to the ceiling and slim drawers can fit far more in the same footprint."),
            ("Finishes and hardware", "Oak, walnut, matte black or brass, with pull-out hampers, valet rods and lighting picked with you in the design step."),
        ],
        faq=[
            ("Can you replace wire shelving?", "Yes. Swapping wire shelves for solid shelving, drawers and proper hanging is one of the most common closets we do."),
            ("Do small NYC closets really benefit?", "Yes. In a small reach-in every inch counts, so double hanging, shelves up to the ceiling and slim drawers make the biggest difference."),
            ("How long does an install take?", "Most closets are installed in one day. We build off-site, so there is very little mess in your home."),
        ],
        before_after=True,
    ),
    "pantry-organization": dict(
        title="Pantry Organization in NYC &amp; Orlando, FL | The Method Home",
        desc="Pantry organization and design in New York City and Orlando, FL. Labeled zones, clear canisters and pull-outs so you can see everything. Free walkthrough, fixed quote.",
        crumb="Pantry organization",
        h1="Pantry organization <i>that stays organized.</i>",
        lede="Labeled zones, clear canisters and pull-outs that put everything in sight, so food stops getting lost in the back and you stop buying doubles.",
        inc_title="A pantry you can read at a glance.",
        inc_intro="We group food the way you shop and cook, then give every group a labeled home.",
        inc=[
            ("Walk-in pantries", "A shelving layout with zones for breakfast, snacks, baking, cans and bulk buys, with the things you grab daily at eye level."),
            ("Cabinet pantries", "Deep cabinets get pull-outs, risers and turntables, so the back of the shelf is as easy to reach as the front."),
            ("Canisters and labels", "Clear containers sized to your shelves and labels for every zone, so restocking is easy for everyone in the house."),
        ],
        faq=[
            ("Will it stay organized?", "That's the point of the system. Every zone is labeled, so anyone in the house knows where things go back."),
            ("Can you work with a small pantry or a single cabinet?", "Yes. A single cabinet pantry often gains the most from pull-outs and risers."),
            ("How long does it take?", "Most pantries take one day, including putting everything away."),
        ],
    ),
    "kitchen-organization": dict(
        title="Kitchen Organization in NYC &amp; Orlando, FL | The Method Home",
        desc="Kitchen cabinet and drawer organization in New York City and Orlando, FL. Dividers, pull-outs and a layout based on how you cook. No remodel needed. Free walkthrough.",
        crumb="Kitchen organization",
        h1="Kitchen organization <i>built around how you cook.</i>",
        lede="Drawer dividers, cabinet pull-outs and a layout planned around your routine, so the things you use every day are always within reach.",
        inc_title="Every drawer and cabinet earns its spot.",
        inc_intro="We watch how you move through the kitchen, then put each thing closest to where it's used.",
        inc=[
            ("Drawers", "Dividers for utensils, knives, wraps and spices, so drawers open to a clear layout instead of a pile."),
            ("Cabinets", "Pull-outs, shelf risers and pot and lid storage that make lower cabinets usable all the way to the back."),
            ("Counters", "Every appliance and tool gets a home off the counter, so the counter stays clear for cooking."),
        ],
        faq=[
            ("Is this a kitchen remodel?", "No. We work with your existing cabinets and add dividers, pull-outs and inserts. No demolition."),
            ("Can you organize a small apartment kitchen?", "Yes. Small kitchens benefit the most from using vertical space and the backs of cabinets."),
            ("How long does it take?", "Most kitchens take one day. Larger kitchens with a pantry can take two."),
        ],
    ),
    "bathroom-organization": dict(
        title="Bathroom Organization in NYC &amp; Orlando, FL | The Method Home",
        desc="Bathroom, vanity and linen closet organization in New York City and Orlando, FL. Clear counters, under-sink storage and labeled drawers. Free walkthrough, fixed quote.",
        crumb="Bathroom organization",
        h1="Bathroom organization <i>for faster mornings.</i>",
        lede="Vanity drawers, linen shelves and under-sink storage that clear the counter and give every product a place you can find half awake.",
        inc_title="Small room, a lot of small things.",
        inc_intro="Bathrooms hold more items per square foot than any other room. We sort them by routine so mornings run quicker.",
        inc=[
            ("Vanity drawers", "Dividers for daily skincare, hair tools and makeup, sorted by who uses them and how often."),
            ("Under the sink", "Risers and pull-out bins around the pipes, so cleaning supplies and backstock stop falling over."),
            ("Linen closets", "Towels, sheets and extras folded and labeled by size and room, with first aid and travel kits easy to grab."),
        ],
        faq=[
            ("Can you work in a small bathroom?", "Yes. In small bathrooms we use the back of the door, the space above the toilet and inside the vanity."),
            ("Do you do shared bathrooms?", "Yes. We give each person their own zone, so everyone knows what's theirs."),
            ("How long does it take?", "A bathroom with a linen closet usually takes part of one day."),
        ],
    ),
    "wardrobe-editing": dict(
        title="Wardrobe Editing in NYC &amp; Orlando, FL | The Method Home",
        desc="Wardrobe editing in New York City and Orlando, FL. We help you decide what stays, then sort everything by category and season. No judgment.",
        crumb="Wardrobe editing",
        h1="Wardrobe editing, <i>without the guilt.</i>",
        lede="We help you decide what stays, then sort and fold everything by category and season. No judgment, and no new furniture needed.",
        inc_title="Less to manage, easier to get dressed.",
        inc_intro="A closet usually feels full because of what's in it, not because it's too small. Editing comes first.",
        inc=[
            ("Edit", "We go piece by piece with you. You decide what stays; we keep things moving and help with the hard calls."),
            ("Sort", "What stays gets grouped by category, color and season, with off-season pieces stored out of the way."),
            ("Set up", "Folding, hanging and labels that make it easy to put laundry away, so the closet stays this way."),
        ],
        faq=[
            ("Do I need a new closet system?", "No. Editing works with the closet you have. If you want a new system later, the edit makes it easier to design."),
            ("What happens to the clothes I don't keep?", "We sort them into bags for donating, selling or passing along, and you decide where they go."),
            ("How long does an edit take?", "Most wardrobes take one session of a few hours. Very large closets may take two."),
        ],
    ),
    "whole-home-organization": dict(
        title="Whole-Home Organization in NYC &amp; Orlando, FL | The Method Home",
        desc="Whole-home organization in NYC and Orlando, FL: garages, laundry rooms, home offices, playrooms and linen closets on one plan. Free walkthrough, fixed quote.",
        crumb="Whole-home organization",
        h1="One system <i>for the whole house.</i>",
        lede="Garages, laundry rooms, offices and playrooms planned together, so every room works the same way and the whole house is easy to keep up.",
        inc_title="Same logic in every room.",
        inc_intro="When every room uses the same rules, everyone in the house learns them once.",
        inc=[
            ("Garages", "Wall shelving and labeled bins for sports gear, tools, pool and beach things, holiday decor and bulk buys, so the car fits again."),
            ("Laundry and linen", "Sorting, folding space and shelves for detergent, towels and sheets, so laundry day moves in one direction."),
            ("Offices and playrooms", "Paper, cords, toys and art supplies in labeled bins at the right height for who uses them."),
        ],
        faq=[
            ("Do we have to do every room at once?", "No. We plan the whole house up front, then you can do it room by room on your own schedule."),
            ("Do you organize garages?", "Yes. Garages are one of the most requested spaces, especially in Orlando."),
            ("How long does it take?", "Whole-home projects usually take a few days. We'll give you a schedule with your fixed quote."),
        ],
    ),
}


def e(s):
    return html.escape(s, quote=False)


def page(slug):
    svc = next(s for s in SERVICES if s[0] == slug)
    p = PAGES[slug]
    url = f"{SITE}/{slug}.html"
    plain_title = html.unescape(p["title"])
    faqs = p["faq"] + SHARED_FAQ
    space_value = svc[2]

    schema_service = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": svc[1],
        "serviceType": svc[1],
        "description": p["desc"],
        "url": url,
        "provider": {
            "@type": "HomeAndConstructionBusiness",
            "name": "The Method Home",
            "url": SITE + "/",
            "telephone": "+1-917-480-9182",
            "image": SITE + "/og-image.jpg?v=2",
            "logo": SITE + "/icon-512.png",
        },
        "areaServed": [
            {"@type": "City", "name": "New York, NY"},
            {"@type": "City", "name": "Orlando, FL"},
        ],
    }
    schema_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
    }
    schema_crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/#services"},
            {"@type": "ListItem", "position": 3, "name": p["crumb"], "item": url},
        ],
    }
    ld = "\n".join(f'<script type="application/ld+json">\n{json.dumps(s, indent=2, ensure_ascii=False)}\n</script>' for s in (schema_service, schema_faq, schema_crumb))

    inc_cards = "\n".join(
        f'''        <a class="service-card" href="#contact" data-space="{e(space_value)}">
          <h3>{e(h)}</h3>
          <p>{e(t)}</p>
          <span class="card-link">Book a consultation <span aria-hidden="true">&rarr;</span></span>
        </a>''' for h, t in p["inc"])

    others = "\n".join(
        f'        <li><a href="/{s}.html"><strong>{e(n)}</strong><span>{e(b)}</span></a></li>'
        for s, n, _, b in SERVICES if s != slug)

    faq_html = "\n".join(
        f'        <details class="faq-item"{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>'
        for i, (q, a) in enumerate(faqs))

    space_opts = "".join(
        f'<option{" selected" if o == space_value else ""}>{e(o)}</option>'
        for o in ["Closet", "Pantry", "Wardrobe editing", "Bathroom", "Kitchen", "Whole-home project", "Remote consultation", "Not sure yet"])

    ba = ""
    if p.get("before_after"):
        ba = '''
  <section id="before-after">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Before &amp; after</p>
        <h2>From bare wire to a place for everything.</h2>
        <p>A craft and supply closet in Central Florida. Warm wood shelves went in over the wire, then every supply was sorted into clear, woven and lidded bins and labeled, so it's easy to find and easy to put back.</p>
      </div>
      <div class="ba-pair">
        <figure class="ba-item">
          <img src="/projects/supply-closet-before.webp" width="900" height="1488" loading="lazy" alt="Before: an empty closet with five bare white wire shelves.">
          <figcaption class="ba-tag">Before</figcaption>
        </figure>
        <figure class="ba-item">
          <img src="/projects/supply-closet-after.webp" width="900" height="1488" loading="lazy" alt="After: the same closet with warm wood shelves holding labeled white bins, clear drawer organizers, art supplies and a woven basket.">
          <figcaption class="ba-tag ba-tag-after">After</figcaption>
        </figure>
      </div>
      <div class="ba-cta">
        <p>Have a closet that looks like the before?</p>
        <a href="#contact" class="btn btn-primary" data-space="Closet">Book a free consultation</a>
      </div>
    </div>
  </section>
'''

    return f'''<!doctype html>
<html lang="en">
<!-- Generated by _tools/build_service_pages.py. Edit the script, not this file. -->
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TJS0H1NBZN"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-TJS0H1NBZN');
</script>
<title>{p["title"]}</title>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preload" href="/fonts/inter-tight.woff2" as="font" type="font/woff2" crossorigin>
<meta name="description" content="{e(p["desc"])}">
<meta name="theme-color" content="#F7F6F3">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Method Home">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.jpg?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png?v=2">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
{ld}
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
<link rel="stylesheet" href="/styles.css?v={CSS_V}">

{header()}

<main id="top" class="city">
  <section class="hero">
    <div class="wrap">
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/#services">Services</a> <span aria-hidden="true">/</span> {e(p["crumb"])}</nav>
        <p class="eyebrow">{e(svc[1])} &middot; NYC &amp; Orlando, FL</p>
        <h1>{p["h1"]}</h1>
        <p class="lede">{e(p["lede"])}</p>
        <div class="hero-ctas">
          <a href="#contact" class="btn btn-primary" data-space="{e(space_value)}">Book a free consultation</a>
          <a href="sms:+19174809182" class="btn btn-ghost">Text (917) 480-9182</a>
        </div>
        <ul class="trust">
          <li>{CHECK}Fixed-quote pricing</li>
          <li>{CHECK}Free walkthrough</li>
          <li>{CHECK}Designed by the founders</li>
          <li>{CHECK}Most rooms done in a day</li>
        </ul>
      </div>
      <aside class="side-card" id="where">
        <p class="eyebrow">Where we work</p>
        <h2>NYC &amp; Orlando, FL</h2>
        <p>Two local teams, one way of working.</p>
        <div class="tags"><span>Manhattan</span><span>Brooklyn</span><span>Queens</span><span>Orlando</span><span>Winter Park</span><span>Lake Nona</span><span>Windermere</span></div>
        <ul class="side-contact">
          <li><a href="mailto:InfoNY@themethodhome.com">{MAIL}InfoNY@themethodhome.com</a></li>
          <li><a href="mailto:InfoFL@themethodhome.com">{MAIL}InfoFL@themethodhome.com</a></li>
          <li><a href="sms:+19174809182">{SMS}Text (917) 480-9182</a></li>
        </ul>
        <a class="side-other" href="/closet-organization-nyc.html">New York City <span aria-hidden="true">&rarr;</span></a>
        <a class="side-other" href="/closet-organization-orlando.html">Orlando, FL <span aria-hidden="true">&rarr;</span></a>
      </aside>
    </div>
  </section>

  <section id="needs">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">What's included</p>
        <h2>{e(p["inc_title"])}</h2>
        <p>{e(p["inc_intro"])}</p>
      </div>
      <div class="service-grid">
{inc_cards}
      </div>
    </div>
  </section>
{ba}
  <section id="process" class="band">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">How it works</p>
        <h2>From first walkthrough to finish day.</h2>
      </div>
      <div class="process-list">
        <div class="process-step"><span class="num">1</span><h3>Walkthrough</h3><p>We visit, measure the space and ask how you use it every day.</p></div>
        <div class="process-step"><span class="num">2</span><h3>Design &amp; fixed quote</h3><p>You get a layout, finish options and one price. No surprises on the invoice.</p></div>
        <div class="process-step"><span class="num">3</span><h3>Build &amp; install</h3><p>We build it off-site and install it ourselves, usually in a single day.</p></div>
        <div class="process-step"><span class="num">4</span><h3>Style &amp; settle in</h3><p>We put everything away, add bins and labels, and show you how it works.</p></div>
      </div>
    </div>
  </section>

  <section id="founder">
    <div class="wrap">
      <div class="founder-card">
        <div>
          <div class="stack" aria-hidden="true"><div class="avatar">JM</div><div class="avatar">MM</div><div class="avatar">AR</div></div>
          <p class="founder-names">Jimena, Michelle &amp; Adriana</p>
        </div>
        <div>
          <blockquote>&ldquo;A good system isn&rsquo;t the one that looks best on install day. <span>It&rsquo;s the one still working a year later.</span>&rdquo;</blockquote>
          <p class="bio">The Method Home is run by its three founders, who design every project. No subcontractor hand-offs: the people who plan your space are the people who build it. <a href="/about.html" class="inline-link">Meet the founders</a></p>
        </div>
      </div>
    </div>
  </section>

  <section id="services" class="band">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">More services</p>
        <h2>Every room follows the same system.</h2>
      </div>
      <ul class="svc-list">
{others}
      </ul>
    </div>
  </section>

  <section id="faq">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Questions</p>
        <h2>{e(svc[1])} questions, answered.</h2>
      </div>
      <div class="faq-list">
{faq_html}
      </div>
    </div>
  </section>

  <section id="contact" class="band">
    <div class="wrap">
      <div>
        <p class="eyebrow">By appointment</p>
        <h2>Begin with a <i>private</i> walkthrough.</h2>
        <p class="contact-intro">Tell us about the space. Here's what happens next:</p>
        <ol class="next-steps">
          <li><b>1</b><span><strong>We reply within one business day</strong> from your local team's inbox.</span></li>
          <li><b>2</b><span><strong>We schedule your free walkthrough</strong> at a time that works for you.</span></li>
          <li><b>3</b><span><strong>You get a fixed quote</strong> with a layout and finish options.</span></li>
        </ol>
        <p class="text-us">Prefer to text? <a href="sms:+19174809182">(917) 480-9182</a></p>
      </div>
      <div class="form-card">
        <div class="tabs" role="tablist">
          <button class="tab" type="button" role="tab" id="tabQuote" aria-selected="true">Request a quote</button>
          <button class="tab" type="button" role="tab" id="tabAsk" aria-selected="false">Quick question</button>
        </div>
        <form id="quoteForm">
          <div class="row">
            <div class="field"><label for="name">Full name</label><input id="name" name="name" type="text" required autocomplete="name" placeholder="Jane Rivera"></div>
            <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email" placeholder="jane@email.com"></div>
          </div>
          <div class="row">
            <div class="field"><label for="location">Location</label><select id="location" name="location" required><option value="">Select one</option><option value="NY">New York City</option><option value="FL">Orlando, FL</option></select></div>
            <div class="field quote-only"><label for="space">Space</label><select id="space" name="space">{space_opts}</select></div>
          </div>
          <div class="field quote-only"><label for="phone">Phone <span class="opt">(optional)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="(555) 555-0134"></div>
          <div class="field"><label for="message" id="msgLabel">Tell us about the space</label><textarea id="message" name="message" placeholder="Room size, what isn't working, when you'd like it done"></textarea></div>
          <div class="field honeypot" aria-hidden="true"><label for="quoteWebsite">Website</label><input id="quoteWebsite" name="website" type="text" tabindex="-1" autocomplete="off"></div>
          <div class="cf-turnstile" data-sitekey="0x4AAAAAAE7TmF4uPYyalERN"></div>
          <button type="submit" class="btn btn-primary" id="submitBtn">Send Request</button>
          <p class="form-msg" id="quoteMsg" role="alert" hidden></p>
          <p class="fine">We reply within one business day. No spam, ever.</p>
        </form>
        <div class="done" id="done" hidden>
          <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="1.6"/><path d="M8 12.5l2.5 2.5L16 9.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <h3 id="doneTitle">Request received.</h3>
          <p id="doneText">Thanks. Here's what happens next:</p>
          <ol id="doneSteps"></ol>
          <button class="btn btn-ghost" type="button" id="againBtn" style="width:auto;">Send another</button>
        </div>
      </div>
    </div>
  </section>
</main>

{footer()}

<div class="mobile-bar" id="mobileBar">
  <a href="#contact" class="btn btn-primary">Consultation</a>
  <a href="sms:+19174809182" class="btn btn-ghost" aria-label="Text us at (917) 480-9182">{SMS}Text</a>
  <a href="#where" class="btn btn-ghost" aria-label="Email us">{MAIL}Email</a>
</div>

<script src="/site.js?v={JS_V}" defer></script>
'''


def header(home=False):
    """Shared site header: links left, centered wordmark, text + quote right."""
    cta = "#contact"
    return f"""<header class="site">
  <nav class="nav nav3 nav4 wrap" aria-label="Main">
    <a class="wordmark" href="/"><img src="/brand/logo-espresso-96.png" width="36" height="36" alt="">The Method Home</a>
    <ul class="nav-left">
      <li><a href="/#services">Services</a></li>
      <li><a href="/#how">How it works</a></li>
      <li><a href="/#work">Our work</a></li>
      <li><a href="/#cities">Cities</a></li>
      <li data-reviews hidden><a href="/#reviews">Reviews</a></li>
    </ul>
    <div class="nav-right">
      <a class="nav-text" href="sms:+19174809182">Text us</a>
      <a href="{cta}" class="nav-cta">Book free consult</a>
      <button class="nav-toggle" id="navToggle" type="button" aria-expanded="false" aria-controls="navMobile" aria-label="Open menu"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><line x1="3" y1="7" x2="21" y2="7"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="17" x2="21" y2="17"/></svg></button>
    </div>
  </nav>
  <div class="nav-mobile wrap" id="navMobile" hidden>
    <a href="/">Home</a>
    <a href="/#services">Services</a>
    <a href="/#how">How it works</a>
    <a href="/#work">Our work</a>
    <a href="/#cities">Cities</a>
    <a href="/#reviews" data-reviews hidden>Reviews</a>
    <a href="/about.html">About</a>
    <a href="sms:+19174809182">Text (917) 480-9182</a>
    <a href="{cta}" class="btn btn-primary">Book a free consult</a>
  </div>
</header>"""


def footer():
    svc_links = "\n".join(f'          <li><a href="/{s}.html">{e(n)}</a></li>' for s, n, _, _ in SERVICES)
    return f"""<footer class="foot3">
  <div class="wrap">
    <p class="foot-mark"><img src="/brand/logo-espresso-96.png" width="32" height="32" alt="">The Method Home</p>
    <div class="foot">
      <div>
        <h4>Services</h4>
        <ul>
{svc_links}
        </ul>
      </div>
      <div>
        <h4>Cities</h4>
        <ul>
          <li><a href="/closet-organization-nyc.html">New York City</a></li>
          <li><a href="/closet-organization-orlando.html">Orlando, FL</a></li>
        </ul>
        <h4 class="foot-gap">Explore</h4>
        <ul>
          <li><a href="/about.html">About the founders</a></li>
          <li><a href="/#how">How it works</a></li>
          <li><a href="/reviews/">Reviews</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:InfoNY@themethodhome.com"><strong>New York:</strong> InfoNY@themethodhome.com</a></li>
          <li><a href="mailto:InfoFL@themethodhome.com"><strong>Orlando:</strong> InfoFL@themethodhome.com</a></li>
          <li><a href="sms:+19174809182"><strong>Text:</strong> (917) 480-9182</a></li>
        </ul>
      </div>
    </div>
    <p class="copy">&copy; 2026 The Method Home &middot; New York, NY &amp; Orlando, FL &middot; <a href="/privacy.html">Privacy Policy</a></p>
  </div>
</footer>"""

if __name__ == "__main__":
    for s in SERVICES:
        out = ROOT / f"{s[0]}.html"
        out.write_text(page(s[0]))
        print("wrote", out.name)
