#!/usr/bin/env python3
"""Builds the BobCat Bay RV Rentals static site into ../docs (served by GitHub Pages).
Edit content here and re-run: python3 src/build.py"""
import json, os, datetime

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SITE = "https://www.bobcatbay.com"
LIVE_URL = "https://swaldrop-commits.github.io/bobcatbay.com"  # where the site is served now; change to SITE after the domain switch

# Contact form: Web3Forms access key (public-safe). Get one free at web3forms.com for steve@bobcatbay.com.
# While empty, the contact page shows phone/email buttons instead of the form.
WEB3FORMS_KEY = "55da14a4-6bbb-4466-a245-a99e4ff13097"
# Availability: public Google Calendar ID (e.g. "abc123@group.calendar.google.com").
# While empty, the availability page asks visitors to call or email for dates.
GCAL_ID = ""

BIZ = {
    "name": "BobCat Bay RV Rentals",
    "legal": "BobCat Bay LLC",
    "phone": "(813) 736-0532",
    "tel": "+18137360532",
    "email": "steve@bobcatbay.com",
    "street": "9225 Bay Plaza Blvd STE 417-1153",
    "city": "Tampa", "state": "FL", "zip": "33619",
}
RV = "2022 Keystone Passport SL 268BHWE"
ADDR_Q = "9225 Bay Plaza Blvd, Tampa, FL 33619"

def pic(name, alt, sizes="100vw", eager=False, cls="", w=1600, h=1027):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="img/{name}-1600.webp" srcset="img/{name}-800.webp 800w, img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" alt="{alt}" width="{w}" height="{h}" {load}{c}>')

NAV = [("index.html", "Home"), ("availability.html", "Availability"), ("contact.html", "Contact")]

def header(current):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{l}</a></li>' for h, l in NAV)
    items += '<li><a class="btn btn--primary" href="contact.html">Book Now</a></li>'
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="container">
  <a class="brand" href="index.html" aria-label="{BIZ['name']} home"><img src="img/logo-wordmark.webp" alt="{BIZ['name']}" width="700" height="179"></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main"><ul>{items}</ul></nav>
</div></header>"""

def footer():
    return f"""<section class="cta-band"><div class="container">
  <div><h2>Ready for your next adventure?</h2><p>Tell us your dates and we'll get you on the road.</p></div>
  <div class="btn-row" style="margin:0"><a class="btn btn--white" href="contact.html">Request Your Dates</a><a class="btn btn--ghost" href="tel:{BIZ['tel']}">Call {BIZ['phone']}</a></div>
</div></section>
<footer class="site-footer"><div class="container">
  <div class="footer-grid">
    <div class="footer-brand"><a href="index.html"><img src="img/logo-mark.webp" alt="{BIZ['name']}" width="400" height="340" loading="lazy"></a></div>
    <div><h3>Explore</h3><ul>{''.join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)}</ul></div>
    <div class="footer-contact"><h3>Contact</h3><ul>
      <li><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></li>
      <li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
      <li><address>{BIZ['street']}<br>{BIZ['city']}, {BIZ['state']} {BIZ['zip']}</address></li></ul></div>
  </div>
  <div class="footer-bottom"><span>© {datetime.date.today().year} {BIZ['legal']}</span><span>Tampa Bay RV rentals</span></div>
</div></footer>
<div class="call-bar"><a href="tel:{BIZ['tel']}">Call Now</a><a href="contact.html">Book Now</a></div>
<script src="js/main.js?v=2" defer></script>"""

def org_schema():
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness", "@id": SITE + "/#business",
        "name": BIZ["name"], "url": SITE + "/", "telephone": BIZ["tel"], "email": BIZ["email"],
        "logo": SITE + "/img/logo-mark.png", "image": SITE + "/img/og-image.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"], "addressLocality": BIZ["city"],
                    "addressRegion": BIZ["state"], "postalCode": BIZ["zip"], "addressCountry": "US"},
        "areaServed": "Tampa Bay, FL", "description": f"Tampa RV rental: {RV} travel trailer, sleeps 8.",
    }

def page(file, title, desc, body, noindex=False):
    canonical = SITE + "/" + ("" if file == "index.html" else file.replace(".html", ""))
    ld = f'<script type="application/ld+json">{json.dumps(org_schema(), separators=(",", ":"))}</script>'
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f2937">
<link rel="icon" href="img/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/icon-180.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css?v=2">
{ld}
</head>
<body>
{header(file)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
"""
    with open(os.path.join(OUT, file), "w") as f:
        f.write(html)

FEATURES = [
    ("Sleeps up to 8", "A queen bed, double bunk beds, a convertible dinette and a fold-out sofa give everyone room to rest."),
    ("Fully equipped kitchen", "Stove, oven, microwave and a large refrigerator, plus plenty of storage for meals and snacks."),
    ("Full bathroom", "Shower, sink and toilet, so you have the comforts of home on the road."),
    ("Outdoor kitchen", "An exterior kitchen with a mini fridge and cooktop for easy cooking at camp."),
    ("Easy to tow", "Under 6,000 lbs dry weight, towable with most full-size SUVs and trucks."),
    ("Year-round comfort", "Ducted A/C and furnace, 30 amp hookup, and solar-ready for off-grid stays."),
]
SPECS = [("Length", "30.7 ft"), ("GVWR", "7,200 lbs"), ("Fresh water", "43 gal"), ("Gray / black water", "38 / 38 gal"),
         ("Power", "30 amp, solar-ready"), ("Heating / cooling", "Ducted A/C &amp; furnace")]
GALLERY = [
    ("rv-exterior-campsite-hero", "Keystone Passport SL travel trailer set up at a campsite with awning out"),
    ("living-area-wide", "Bright living area with sofa, dinette and large windows"),
    ("kitchen-fridge-and-oven", "RV kitchen with stainless refrigerator, oven and microwave"),
    ("kitchen-sink-and-stove", "Kitchen sink and three-burner stove"),
    ("dinette-booth", "Dinette booth that converts to a bed"),
    ("dinette-and-sofa", "Dinette and sofa seating"),
    ("sofa", "Fold-out sofa"),
    ("queen-bedroom", "Queen bedroom with overhead storage"),
    ("bedroom-to-living-area", "View from the queen bedroom toward the living area"),
    ("bunk-beds", "Double bunk beds for kids"),
    ("bathroom-shower", "Full shower in the bathroom"),
    ("bathroom-sink", "Bathroom sink and vanity"),
    ("outdoor-kitchen", "Outdoor kitchen with two-burner cooktop"),
]

def build_home():
    feats = "".join(f'<div class="card reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in FEATURES)
    specs = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in SPECS)
    gal = "".join(f'<figure><a href="img/{n}-1600.webp" data-lightbox data-caption="{a}">{pic(n, a, sizes="(max-width:700px) 50vw, 33vw")}</a></figure>' for n, a in GALLERY[1:])
    body = f"""<section class="hero"><picture>{pic("rv-exterior-campsite-hero", "", eager=True)}</picture><div class="container">
<span class="eyebrow">Tampa Bay RV Rentals</span>
<h1>Explore the great outdoors in our {RV}</h1>
<p class="lead">Comfort, convenience and adventure in one easy-to-tow travel trailer. Ideal for family getaways, weekends away or longer trips.</p>
<div class="btn-row"><a class="btn btn--primary" href="contact.html">Rent This RV</a><a class="btn btn--ghost" href="availability.html">Check Availability</a></div>
</div></section>

<section class="section"><div class="container">
<div class="center"><span class="eyebrow">Key features</span><h2>Everything you need for a memorable road trip</h2></div>
<div class="grid-3">{feats}</div>
</div></section>

<section class="section section--alt"><div class="container">
<div class="center"><span class="eyebrow">Take a look inside</span><h2>Spacious, modern and ready to go</h2></div>
<div class="gallery">{gal}</div>
</div></section>

<section class="section"><div class="container split">
<div><span class="eyebrow">Specifications</span><h2>RV specs</h2><dl class="specs">{specs}</dl>
<h3>Floor plan</h3><img class="floorplan" src="img/floor-plan-268bhwe.webp" alt="Keystone Passport SL 268BH floor plan" width="540" height="293" loading="lazy"></div>
<div><span class="eyebrow">Included</span><h2>What your rental includes</h2>
<ul class="checks"><li><strong>Essentials:</strong> fresh linens, kitchen utensils, basic cookware and cleaning supplies.</li>
<li><strong>Optional add-ons:</strong> outdoor camping chairs, grill and generator.</li></ul>
<p>Questions or ready to book? <a href="contact.html">Contact us</a> or call <a href="tel:{BIZ['tel']}">{BIZ['phone']}</a>.</p></div>
</div></section>

<section class="section section--alt"><div class="container split split--center">
<div>{pic("owner-family-photo", "The owners of BobCat Bay RV Rentals", sizes="(max-width:800px) 100vw, 40vw", cls="rounded", w=1600, h=1600)}</div>
<div><span class="eyebrow">About us</span><h2>Locally owned in Tampa</h2>
<p class="lead">We own and take care of this RV ourselves. It's cleaned and checked before every trip, and you deal directly with the owner from booking to drop-off.</p>
<div class="btn-row"><a class="btn btn--outline" href="contact.html">Request Your Dates</a></div></div>
</div></section>"""
    page("index.html", "Tampa RV Rental | BobCat Bay RV Rentals",
         f"Rent our {RV} in Tampa. Sleeps 8, full kitchen and bath, outdoor kitchen, easy to tow. Perfect for family trips and weekends.", body)

def build_availability():
    if GCAL_ID:
        cal = (f'<div class="cal"><iframe title="RV availability calendar" loading="lazy" '
               f'src="https://calendar.google.com/calendar/embed?src={GCAL_ID}&ctz=America%2FNew_York&mode=MONTH&showPrint=0&showTabs=0&showCalendars=0&showTitle=0" '
               f'frameborder="0" scrolling="no"></iframe></div><p class="note">Dates shown are booked. Open dates are available.</p>')
    else:
        cal = (f'<div class="card center"><h3>Ask us about your dates</h3><p>Call, text or email and we\'ll confirm availability right away.</p>'
               f'<div class="btn-row" style="justify-content:center"><a class="btn btn--primary" href="contact.html">Request Dates</a>'
               f'<a class="btn btn--outline" href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a></div></div>')
    body = f"""<section class="page-head"><div class="container"><span class="eyebrow">Availability</span><h1>Check RV availability</h1>
<p class="lead">See when our {RV} is open and plan your next trip.</p></div></section>
<section class="section"><div class="container">{cal}</div></section>"""
    page("availability.html", "RV Availability | BobCat Bay RV Rentals, Tampa FL",
         f"Check availability for our {RV} RV rental in Tampa, and plan your next trip.", body)

def build_contact():
    if WEB3FORMS_KEY:
        form = f"""<form class="form" method="POST" action="https://api.web3forms.com/submit">
  <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
  <input type="hidden" name="subject" value="New RV rental request from bobcatbay.com">
  <input type="hidden" name="from_name" value="BobCat Bay website">
  <input type="hidden" name="redirect" value="{LIVE_URL}/thank-you.html">
  <input type="checkbox" name="botcheck" class="hidden" style="display:none">
  <fieldset><legend>Your trip</legend>
  <div class="form-row"><label>Pick-up date *<input type="date" name="pickup_date" required></label>
  <label>Return date *<input type="date" name="return_date" required></label></div>
  <label>Rental location (where the RV is going) *<input name="rental_location" required placeholder="Campground, RV park or address"></label>
  <div class="form-row"><label>People staying in the camper *<select name="people" required><option value="">Choose</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option></select></label>
  <label>Pets staying in the camper *<select name="pets" required><option value="">Choose</option><option>No pets</option><option>1</option><option>2</option><option>3</option></select></label></div>
  <label>Pet details (breed, age and weight)<textarea name="pet_details" rows="2"></textarea></label>
  </fieldset>
  <fieldset><legend>About you</legend>
  <div class="form-row"><label>Full name *<input name="name" required autocomplete="name"></label>
  <label>Phone *<input type="tel" name="phone" required autocomplete="tel"></label></div>
  <label>Email *<input type="email" name="email" required autocomplete="email"></label>
  <label>Street address<input name="street" autocomplete="address-line1"></label>
  <label>Address line 2<input name="address_line_2" autocomplete="address-line2"></label>
  <div class="form-row form-row--3"><label>City<input name="city" autocomplete="address-level2"></label>
  <label>State<input name="state" autocomplete="address-level1"></label>
  <label>ZIP<input name="zip" autocomplete="postal-code" inputmode="numeric"></label></div>
  </fieldset>
  <label>Anything else about your stay<textarea name="message" rows="4"></textarea></label>
  <button class="btn btn--primary" type="submit">Send Request</button>
  <p class="note">We never share your information.</p>
</form>"""
    else:
        form = f"""<div class="card"><h3>Send us your dates</h3><p>Email or call with your rental dates, where you're headed and how many people, and we'll get right back to you.</p>
<div class="btn-row"><a class="btn btn--primary" href="mailto:{BIZ['email']}?subject=RV%20rental%20inquiry">Email {BIZ['email']}</a><a class="btn btn--outline" href="tel:{BIZ['tel']}">Call {BIZ['phone']}</a></div></div>"""
    body = f"""<section class="page-head"><div class="container"><span class="eyebrow">Contact</span><h1>Request your RV rental</h1>
<p class="lead">Send your dates and trip details and we'll confirm availability and get your booking started. Questions? Call or email anytime.</p></div></section>
<section class="section"><div class="container split split--form">
<div>{form}</div>
<div class="contact-info"><h2>Prefer to talk?</h2><ul>
<li><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></li><li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
<li><address>{BIZ['street']}<br>{BIZ['city']}, {BIZ['state']} {BIZ['zip']}</address></li></ul>
<div class="map"><iframe title="Map" loading="lazy" src="https://www.google.com/maps?q={ADDR_Q.replace(' ', '+')}&output=embed"></iframe></div></div>
</div></section>"""
    page("contact.html", "Contact BobCat Bay RV Rentals | Tampa RV Rental",
         "Book or ask about our Tampa RV rental. Contact BobCat Bay RV Rentals for dates, rates and reservations.", body)

def build_misc():
    page("thank-you.html", "Thank You | BobCat Bay RV Rentals", "Thanks for reaching out.",
         '<section class="page-head"><div class="container"><h1>Thanks! We got your request.</h1><p class="lead">We\'ll get back to you shortly.</p>'
         '<div class="btn-row"><a class="btn btn--primary" href="index.html">Back to Home</a></div></div></section>', noindex=True)
    page("404.html", "Page Not Found | BobCat Bay RV Rentals", "Page not found.",
         '<section class="page-head"><div class="container"><h1>Page not found</h1><p class="lead">That page has moved or doesn\'t exist.</p>'
         '<div class="btn-row"><a class="btn btn--primary" href="/">Go to Home</a></div></div></section>', noindex=True)
    # Old WebStarts addresses -> new pages
    for old, new in [("index", "/"), ("rv_rental_details", "/")]:
        os.makedirs(os.path.join(OUT, old), exist_ok=True)
        with open(os.path.join(OUT, old, "index.html"), "w") as f:
            f.write(f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={new}"><link rel="canonical" href="{SITE}{new}"><title>Redirecting</title>')
    today = datetime.date.today().isoformat()
    urls = [SITE + "/", SITE + "/availability", SITE + "/contact"]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(OUT, "site.webmanifest"), "w") as f:
        json.dump({"name": BIZ["name"], "short_name": "BobCat Bay", "icons": [
            {"src": "img/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
            "theme_color": "#1f2937", "background_color": "#ffffff", "display": "standalone"}, f)

if __name__ == "__main__":
    for d in ("", "css", "js", "img"): os.makedirs(os.path.join(OUT, d), exist_ok=True)
    build_home(); build_availability(); build_contact(); build_misc()
    print("built")
