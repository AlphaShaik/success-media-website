"""Builds the Success Media site pages from _build/content.py (copy from docs/content-overhaul.md).

Run from the site folder:   python3 _build/build.py

Writes: services.html, services/*.html (8), pricing.html, work.html, about.html, contact.html, privacy.html,
blog.html (Insights), 404.html, sitemap.xml, robots.txt, llms.txt.
Also refreshes the shared blocks inside index.html between <!--@NAME--> and <!--/@NAME--> markers,
so the menu, footer, testimonials, FAQ, Ask AI block and closing call to action match on every page.
GitHub Pages ignores this _build folder.
"""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
# PREVIEW = True while the site lives on GitHub Pages: every page is marked noindex, images in link previews
# load from the GitHub Pages copy, and 404.html links start with /success-media-website/.
# At go-live (docs/go-live.md) set PREVIEW = False and run this script again.
PREVIEW = True
PREVIEW_NOINDEX = PREVIEW
V = '20261222'   # bump to make browsers fetch fresh CSS and JS after a change
ASSET_BASE = 'https://alphashaik.github.io/success-media-website' if PREVIEW else SITE

# The site stays plain HTML on successmedia.co.za, so every page keeps its file name as its address.
class _Canon(dict):
    def __missing__(self, rel): return '/' + rel
CANON = _Canon({'index.html': '/'})

ARR = '<span class="arr" aria-hidden="true">↗</span>'

def write(rel, content):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(content); print('wrote', rel)

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

ORG_ID = SITE + '/#organization'
def org_ld():
    return {'@context': 'https://schema.org', '@type': ['Organization', 'ProfessionalService'], '@id': ORG_ID, 'name': 'Success Media',
            'legalName': 'Success Media (Pty) Ltd', 'url': SITE + '/', 'logo': ASSET_BASE + '/assets/logo.png',
            'image': ASSET_BASE + '/assets/img/share.jpg', 'description': POSITIONING,
            'telephone': PHONE_TEL, 'email': EMAIL, 'foundingDate': '2024-02',
            'founder': [{'@type': 'Person', 'name': 'Mikal Subramoney'}, {'@type': 'Person', 'name': 'Muhammad Shaik'}],
            'address': {'@type': 'PostalAddress', 'streetAddress': ADDRESS[0], 'addressLocality': 'Midrand', 'addressRegion': 'Gauteng',
                        'postalCode': ADDRESS[3], 'addressCountry': 'ZA'},
            'areaServed': {'@type': 'Country', 'name': 'South Africa'}, 'priceRange': f'From {P_CONTENT} a month, excluding VAT',
            'sameAs': [u for _, u in SOCIALS]}

def crumbs_ld(trail):
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}]
    for i, (name, rel) in enumerate(trail, 2):
        items.append({'@type': 'ListItem', 'position': i, 'name': name, 'item': SITE + CANON[rel]})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}

def faq_ld(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

HIDDEN = {'blog.html', '404.html'}   # always noindex and left out of the sitemap (Insights stays hidden until the first two posts are ready)

def meta(title, desc, rel, p, lds=()):
    url = SITE + CANON[rel]
    robots = '<meta name="robots" content="noindex, follow" />\n' if (PREVIEW_NOINDEX or rel in HIDDEN) else ''
    return f'''<title>{e(title)}</title>
<meta name="description" content="{e(desc)}" />
{robots}<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Success Media" />
<meta property="og:title" content="{e(title)}" />
<meta property="og:description" content="{e(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{ASSET_BASE}/assets/img/share.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:locale" content="en_ZA" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="{p}assets/logo.png" />
''' + '\n'.join(ld(x) for x in lds)

def head(title, desc, rel, p, lds=()):
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
{meta(title, desc, rel, p, lds)}
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Sora:wght@300;400;500;600;700;800&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{p}assets/site.css?v={V}" />
<link rel="stylesheet" href="{p}assets/content.css?v={V}" />
</head>
<body>
<div class="aurora" aria-hidden="true"></div>'''

NAV_ITEMS = [('work', 'Work', 'work.html'), ('services', 'Services', 'services.html'), ('pricing', 'Pricing', 'pricing.html'),
             ('about', 'About', 'about.html'), ('contact', 'Contact', 'contact.html')]

def nav(p, current, home=False):
    h = ' data-hover' if home else ''
    links = '\n'.join(f'    <a class="lnk{" is-current" if k == current else ""}" href="{p}{href}"{" aria-current=\"page\"" if k == current else ""}{h}>{label}</a>'
                      for k, label, href in NAV_ITEMS)
    drawer = '\n'.join(f'  <a href="{p}{href}">{label}</a>' for k, label, href in [('home', 'Home', 'index.html')] + NAV_ITEMS)
    brand = '#top' if home else f'{p}index.html'
    return f'''<header class="site" id="header">
  <a href="{brand}" class="brand"{h}><img src="{p}assets/logo.png" alt="Success Media home" /></a>
  <nav class="menu" aria-label="Main">
{links}
    <span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}{CTA_PRIMARY[1]}"{h}>{CTA_PRIMARY[0]} {ARR}</a></span>
    <button class="burger" id="burger" aria-label="Open menu"{h}><i></i></button>
  </nav>
</header>
<div class="drawer" id="drawer">
  <button class="close" id="drawerClose"{h}>Close ✕</button>
{drawer}
  <a class="btn btn-gold drawer-cta" href="{p}{CTA_PRIMARY[1]}">{CTA_PRIMARY[0]} {ARR}</a>
</div>'''

SOC_ICON = {
    'Instagram': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>',
    'TikTok': '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.2 4.4 5 4.6"/>',
    'LinkedIn': '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7.5 10.5V17M7.5 7.2v.1M11 17v-6.5M11 13.5c0-2 1.2-3 2.7-3s2.8 1 2.8 3V17"/>',
    'Facebook': '<path d="M14 21v-8h2.7l.4-3H14V8.2c0-.9.3-1.5 1.6-1.5H17V4.1c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4V10H8.2v3h2.6v8"/>',
}

def socials_row(p=''):
    return '<div class="soc-row">' + ''.join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="Success Media on {n}"><svg viewBox="0 0 24 24" aria-hidden="true">{SOC_ICON[n]}</svg></a>'
        for n, u in SOCIALS) + '</div>'

def footer(p, home=False, scripts=True):
    h = ' data-hover' if home else ''
    svc = '\n'.join(f'          <li><a href="{p}services/{s["slug"]}.html">{e(s.get("short", s["name"]))}</a></li>' for s in SERVICES)
    out = f'''<footer class="site">
  <div class="wrap">
    <div class="f-grid f-grid5">
      <div>
        <img src="{p}assets/logo.png" alt="Success Media" />
        <p>{e(POSITIONING)}</p>
        {socials_row(p)}
        <a class="ask-link" href="{p}index.html#ask-ai">Ask AI about Success Media {ARR}</a>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="{p}work.html">Work</a></li>
          <li><a href="{p}about.html">About</a></li>
          <li><a href="{p}pricing.html">Pricing</a></li>
          <li><a href="{p}contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
{svc}
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp us</a></li>
          <li class="addr">{"<br />".join(ADDRESS[:3])}, {ADDRESS[3]}</li>
        </ul>
      </div>
      <div>
        <h4>Studio</h4>
        <ul>
          <li><a href="{p}contact.html#studio">Success Studios, our podcast and content studio</a></li>
        </ul>
      </div>
    </div>
    <div class="f-bottom"><span>© <span data-year>2026</span> {LEGAL} <a href="{p}privacy.html">Privacy policy.</a></span><button type="button" class="link-btn" data-cookie-settings{h}>Cookie settings</button></div>
  </div>
</footer>
<div class="cookie-bar" id="cookieBar" role="region" aria-label="Cookie notice" hidden>
  <p>We use cookies to see which pages and adverts work. <a href="{p}privacy.html#cookies">Read more</a></p>
  <div class="cb-btns"><button type="button" class="btn btn-ghost" data-consent="declined"{h}>Decline</button><button type="button" class="btn btn-gold" data-consent="accepted"{h}>Accept</button></div>
</div>'''
    if scripts:
        out += f'''
<script src="{p}assets/content.js?v={V}" defer></script>
<script src="{p}assets/site.js?v={V}"></script>
<script type="module" src="{p}assets/fx.js?v={V}"></script>
</body>
</html>
'''
    return out

def crumbs(p, trail):
    parts = [f'<a href="{p}index.html">Home</a>']
    for label, href in trail:
        parts.append('<span>/</span>')
        parts.append(f'<a href="{p}{href}">{e(label)}</a>' if href else f'<b>{e(label)}</b>')
    return '<nav class="crumbs reveal" aria-label="Breadcrumb">' + ''.join(parts) + '</nav>'

def btn_primary(p, style=''):
    return f'<span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}{CTA_PRIMARY[1]}"{style}>{CTA_PRIMARY[0]} {ARR}</a></span>'

def logo_html(key, p, cls='lg'):
    name, f = LOGO[key]
    if f: return f'<img class="{cls}" src="{p}assets/logos/{f}" alt="{e(name)} logo" loading="lazy" />'
    return f'<span class="{cls} lg-txt">{e(name)}</span>'

# ------------------------------------------------------------------ shared blocks
def testimonials(p, home=False):
    cards = []
    for name, f, q in TESTIMONIALS:
        mark = (f'<img class="mark" src="{p}assets/logos/{f}" alt="{e(name)} logo" />' if f else f'<span class="mark-txt">{e(name)}</span>')
        cards.append(f'''          <figure class="t-card">
            <div class="t-logo">{mark}</div>
            <div class="t-body">
              <div class="q">“</div>
              <blockquote>{e(q)}</blockquote>
              <figcaption class="who"><div><b>Marketing team, {e(name)}</b></div></figcaption>
            </div>
          </figure>''')
    ip = ' ink-panel' if home else ''
    return f'''  <section class="solid light" style="overflow:hidden">
    <div class="wrap">
      <div class="t-head reveal">
        <div class="{ip.strip()}">
          <div class="eyebrow">Testimonials</div>
          <h2 class="title">What our clients say</h2>
        </div>
        {f'<p class="lead{ip}" style="max-width:360px">Drag to read what the brands we work with have to say.</p>' if home else ''}
      </div>
      {f'''<div class="t-viewport" id="tView" data-cursor="Drag">
        <div class="t-track" id="tTrack">
{chr(10).join(cards)}
        </div>
      </div>
      <div class="t-progress"><i id="tBar"></i></div>''' if home else f'''<div class="t-grid" data-stagger>
{chr(10).join(c.replace('class="t-card"', 'class="t-card reveal"') for c in cards)}
      </div>'''}
    </div>
  </section>'''

def faq_html(p, items, home=False, open_first=True):
    qas = '\n'.join(f'        <div class="qa{" is-open" if (i == 0 and open_first) else ""}"><button type="button" aria-expanded="{"true" if (i == 0 and open_first) else "false"}" data-cursor="{"Close" if (i == 0 and open_first) else "Open"}"><span>{e(q)}</span><i class="pm"></i></button>'
                    f'<div class="ans"><div><p>{e(a)}</p></div></div></div>' for i, (q, a) in enumerate(items))
    ip = ' ink-panel' if home else ''
    return f'''  <section class="solid light">
    <div class="wrap faq">
      <div class="faq-side reveal{ip}">
        <div class="eyebrow">FAQ</div>
        <h2 class="title">Questions we <span class="grad-text">get asked</span></h2>
        <p class="lead">Can't find your answer? WhatsApp us or book a strategy call.</p>
        <span class="magnetic" data-magnetic><a class="btn btn-ghost" href="{WHATSAPP}" target="_blank" rel="noopener">{CTA_WA[0]} {ARR}</a></span>
      </div>
      <div class="qa-list reveal{ip}"{' id="faq"' if home else ''}>
{qas}
      </div>
    </div>
  </section>'''

def ask_ai(p, home=False):
    q = urllib.parse.quote(ASK_PROMPT, safe='')
    btns = '\n'.join(f'        <a class="ai-btn" href="{u.format(q=q)}" target="_blank" rel="noopener" data-askai="{n}"{" data-copy-prompt" if n == "Gemini" else ""}>{n} {ARR}</a>'
                     for n, u in ASK_LINKS)
    return f'''  <section class="solid ask-ai" id="ask-ai">
    <div class="wrap">
      <div class="ask-box reveal">
        <div>
          <div class="eyebrow">Ask AI</div>
          <h2 class="title">Still deciding? <span class="grad-text">Ask AI about us.</span></h2>
          <p class="lead">Want a second opinion? Ask your favourite AI assistant why Success Media is a strong choice for your business. One click opens the question for you.</p>
        </div>
        <div class="ai-btns" data-prompt="{e(ASK_PROMPT)}">
{btns}
        </div>
        <p class="ai-toast" role="status" aria-live="polite"></p>
      </div>
    </div>
  </section>'''

def closing(p, home=False):
    word = '<span class="grad-text slam-cta">content funnel</span>' if home else '<span class="grad-text">content funnel</span>'
    return f'''  <section class="cta band"{' id="contact"' if home else ''}>
    <div class="wrap">
      <div class="eyebrow reveal" style="justify-content:center">Let's talk</div>
      <h2 class="reveal">Let's map your {word}</h2>
      <p class="lead reveal">Book a 30-minute strategy call. We'll look at how you sell today and show you the first three pieces of content we would make for you.</p>
      <div class="cta-row reveal">
        {btn_primary(p, ' style="padding:18px 32px;font-size:16px"')}
        <span class="magnetic" data-magnetic><a class="btn btn-ghost" href="{WHATSAPP}" target="_blank" rel="noopener" style="padding:18px 32px;font-size:16px">{CTA_WA[0]}</a></span>
      </div>
    </div>
  </section>'''

def strip_logo(key, p):
    # pre-whitened PNGs (assets/logos/strip/) so the moving row needs no live CSS filter and no heavy SVGs
    name, f = LOGO[key]
    stem = f.rsplit('.', 1)[0]
    path = os.path.join(ROOT, 'assets', 'logos', 'strip', stem + '.png')
    if not os.path.exists(path): return logo_html(key, p, 'lg')
    import struct
    with open(path, 'rb') as fh: w, h = struct.unpack('>II', fh.read(24)[16:24])
    return f'<img class="lg lgw" src="{p}assets/logos/strip/{stem}.png" alt="{e(name)} logo" width="{round(w * 36 / h)}" height="36" decoding="async" />'

def logo_strip(p):
    imgs = ''.join(strip_logo(k, p) for k in STRIP)
    return f'''  <section class="logo-strip" aria-label="Brands we've made content for">
    <h2 class="strip-title">Brands we've made content for</h2>
    <div class="marquee" id="marquee" data-cursor="Swipe">
      <div class="marquee-track" id="mtrack">{imgs}</div>
    </div>
  </section>'''

def how_it_works(home=False):
    rows = '\n'.join(f'''        <div class="ap-row reveal" data-desc="{e(d)}">
          <span class="n">{i:02d}</span><h3 data-text="{e(t.rstrip('.'))}"><span class="ol">{e(t.rstrip('.'))}</span></h3>
          <p class="inline">{e(d)}</p>
        </div>''' for i, (t, d) in enumerate(HOW_STEPS, 1))
    return f'''  <section class="solid">
    <div class="wrap">
      <div class="reveal">
        <div class="eyebrow">Our process</div>
        <h2 class="title">How it <span class="grad-text">works</span></h2>
      </div>
      <div class="approach-list"{' id="approach"' if home else ''}>
{rows}
      </div>
    </div>
    {'<div class="ap-float" id="apFloat"><b></b><span></span></div>' if home else ''}
  </section>'''

def steps_cards():
    return '\n'.join(f'''        <article class="feature reveal">
          <span class="n">{i:02d}</span>
          <h3>{e(t.rstrip('.'))}</h3>
          <p>{e(d)}</p>
        </article>''' for i, (t, d) in enumerate(HOW_STEPS, 1))

def case_card(c, p, tag='article'):
    logos = ''.join(logo_html(k, p, 'lg') for k in c['logos'])
    filt = ' '.join(c['filters'])
    res = ''
    if c.get('quote') is not None:
        res = f'<blockquote>“{e(TESTIMONIALS[c["quote"]][2])}”<cite>Marketing team, {e(TESTIMONIALS[c["quote"]][0])}</cite></blockquote>'
    elif c.get('result'):
        res = f'<p class="res">{e(c["result"])}</p>'
    tags = ''.join(f'<span>{e(f)}</span>' for f in c['filters']) + (f'<span class="ind">{e(c["industry"])}</span>' if c['industry'] else '')
    return f'''        <{tag} class="case reveal" data-filters="{e(filt)}" data-industry="{e(c['industry'] or '')}">
          <div class="case-logos">{logos}</div>
          <div class="case-body">
            <div class="case-tags">{tags}</div>
            <h3>{e(c['client'])}</h3>
            <p>{e(c['made'])}</p>
            {res}
          </div>
        </{tag}>'''

def svc_card(g, p, home=False):
    return f'''        <a class="svc tilt reveal" href="{p}services.html#{g['id']}" data-cursor="Explore">
          <div class="ico"><svg viewBox="0 0 24 24">{ICONS[g['id']]}</svg></div>
          <span class="go" aria-hidden="true">→</span>
          <h3>{e(g['title'])}</h3>
          <p>{e(g['line'])}</p>
        </a>'''

def page(rel, title, desc, current, body, lds=(), p=''):
    write(rel, head(title, desc, rel, p, lds) + nav(p, current) + body + footer(p))

# ------------------------------------------------------------------ Services
def page_services():
    p = ''
    blocks = []
    for i, g in enumerate(GROUPS, 1):
        items = []
        for slug in g['services']:
            s = SVC[slug]
            get = ''.join(f'<li>{e(x)}</li>' for x in s['get'])
            extra = ''.join(f'<p><strong>{e(h)}:</strong> {e(t)}</p>' for h, t in s.get('extra', []))
            sl = (f'<div class="partner"><img src="{p}assets/logos/searchly.png" alt="Searchly logo" /><span>Search partner</span></div>' if s.get('searchly') else '')
            items.append(f'''          <div class="grp-svc">
            <h3><a href="services/{slug}.html">{e(s['name'])} <span aria-hidden="true">→</span></a></h3>
            <p>{e(s['desc'])}</p>
            <h4>What you get</h4>
            <ul class="ticks-list">{get}</ul>
            {extra}{sl}
          </div>''')
        blocks.append(f'''      <article class="grp reveal" id="{g['id']}">
        <div class="grp-head">
          <span class="n">{i:02d}</span>
          <div class="ico"><svg viewBox="0 0 24 24">{ICONS[g['id']]}</svg></div>
          <h2>{e(g['title'])}</h2>
          <p>{e(g['line'])}</p>
        </div>
        <div class="grp-list">
{chr(10).join(items)}
        </div>
      </article>''')
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Services', None)])}
      <div class="eyebrow reveal">Services</div>
      <h1 class="reveal">Everything your content needs, <span class="grad-text">under one roof</span></h1>
      <p class="lead reveal">Strategy, production, studio, social, influencers, paid ads and e-commerce content, from one team that knows your business. Take a monthly partnership or book a single project.</p>
      <div class="hero-ctas2 reveal">{btn_primary(p)}<a class="btn btn-ghost" href="pricing.html">See how we work</a></div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap groups">
{chr(10).join(blocks)}
    </div>
  </section>
{ask_ai(p)}
{closing(p)}
</main>'''
    page('services.html', 'Video, Social, Podcast, Ads and E-commerce Content | Success Media',
         'Strategy, video production, Success Studios, social media, influencers, paid ads and e-commerce content from one Johannesburg team.',
         'services', body, [crumbs_ld([('Services', 'services.html')])])

def page_service(s):
    p = '../'
    g = GRP[s['group']]
    gets = '\n'.join(f'''        <article class="feature reveal">
          <span class="ico"><svg viewBox="0 0 24 24">{ICONS[s['group']]}</svg></span>
          <p>{e(x)}</p>
        </article>''' for x in s['get'])
    extra = ''.join(f'<div class="extra reveal"><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in s.get('extra', []))
    if s.get('searchly'):
        extra += f'<div class="partner reveal"><img src="{p}assets/logos/searchly.png" alt="Searchly logo" /><span>Search partner</span></div>'
    work = '\n'.join(case_card(CASE[c], p) for c in s['work'])
    name = s['name']
    rel = f'services/{s["slug"]}.html'
    svc_ld = {'@context': 'https://schema.org', '@type': 'Service', 'name': name, 'serviceType': name, 'description': s['desc'],
              'provider': {'@id': ORG_ID, '@type': 'Organization', 'name': 'Success Media'}, 'areaServed': {'@type': 'Country', 'name': 'South Africa'},
              'url': SITE + CANON[rel],
              'offers': {'@type': 'Offer', 'description': f'Monthly content partnerships from {P_CONTENT} a month, excluding VAT',
                         'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': P_CONTENT_NUM, 'priceCurrency': 'ZAR', 'unitText': 'MONTH',
                                                'valueAddedTaxIncluded': False}}}
    if s['slug'] == 'paid-ads':
        svc_ld['offers'] = {'@type': 'Offer', 'description': f'Growth partnerships from {P_GROWTH} a month plus ad spend, excluding VAT',
                            'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': P_GROWTH_NUM, 'priceCurrency': 'ZAR', 'unitText': 'MONTH',
                                                   'valueAddedTaxIncluded': False}}
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Services', 'services.html'), (name, None)])}
      <div class="eyebrow reveal">{e(g['title'])}</div>
      <h1 class="reveal">{e(name)}</h1>
      <p class="tagline reveal">{e(g['line'])}</p>
      <p class="lead reveal">{e(s['desc'])}</p>
      <div class="hero-ctas2 reveal">{btn_primary(p)}<a class="btn btn-ghost" href="{p}services.html">All services</a></div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">What you get</div><h2 class="title">What you <span class="grad-text">get</span></h2></div></div>
      <div class="features get-grid">
{gets}
      </div>
      {f'<div class="extras">{extra}</div>' if extra else ''}
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">Our process</div><h2 class="title">How it <span class="grad-text">works</span></h2></div></div>
      <div class="features steps">
{steps_cards()}
      </div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">Related work</div><h2 class="title">Work for brands <span class="grad-text">like yours</span></h2></div>
        <a class="btn btn-ghost reveal" href="{p}work.html">{CTA_WORK[0]} {ARR}</a></div>
      <div class="cases">
{work}
      </div>
    </div>
  </section>
{faq_html(p, s['faq'])}
{ask_ai(p)}
{closing(p)}
</main>'''
    page(rel, f'{name} in Johannesburg | Success Media', g['line'], 'services', body,
         [svc_ld, faq_ld(s['faq']), crumbs_ld([('Services', 'services.html'), (name, rel)])], p)

# ------------------------------------------------------------------ Pricing
def page_pricing():
    p = ''
    cards = [
        dict(name='Content partnership', price=f'From {P_CONTENT}', unit='a month', what='Monthly content planned around how you sell',
             inc=['Strategy session', 'Monthly content plan', 'Production', 'Editing', 'Captions, scheduling and posting', 'Live dashboard and monthly report'],
             best='Brands that need to show up every week', btn=CTA_PRIMARY),
        dict(name='Growth partnership', price=f'From {P_GROWTH}', unit='a month plus ad spend', what='A content partnership plus paid ads and lead generation',
             inc=['All of the content partnership', 'Ad campaigns', 'Qualifying lead forms', 'WhatsApp follow-up', 'Lead reporting'],
             best='Businesses that want measurable leads', btn=CTA_PRIMARY, featured=True),
        dict(name='Projects and studio', price='Quoted per brief', unit='', what='Once-off films, events, premieres, product shoots, podcast episodes and studio bookings',
             inc=['A brief', 'A fixed quote', 'A delivery date'], best='A launch, an event or a one-off need', btn=('Get a quote', 'contact.html')),
    ]
    html_cards = []
    for c in cards:
        f = c.get('featured')
        unit = f' <small>{e(c["unit"])}</small>' if c['unit'] else ''
        lis = ''.join(f'<li>{e(x)}</li>' for x in c['inc'])
        html_cards.append(f'''        <div class="pkg{" featured" if f else ""} tilt reveal">
          {'<span class="badge">Best for leads</span>' if f else ''}
          <h3>{e(c['name'])}</h3>
          <p class="desc">{e(c['what'])}</p>
          <div class="from">Starting price</div>
          <div class="price">{e(c['price'])}{unit}</div>
          <div class="from inc">Always included</div>
          <ul>{lis}</ul>
          <p class="best"><b>Best for:</b> {e(c['best'])}</p>
          <span class="magnetic" data-magnetic style="display:block"><a class="btn {"btn-gold" if f else "btn-ghost"}" href="{c['btn'][1]}">{e(c['btn'][0])} {ARR}</a></span>
        </div>''')
    addons = ['Community management', 'Influencer campaigns', 'Actors and presenters', 'Extra shoot days', 'Podcast episodes in Success Studios',
              'Event coverage', 'Photography', 'AI product ads', 'Google Search ads through Searchly']
    tags = ''.join(f'<span>{e(a)}</span>' for a in addons)
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Pricing', None)])}
      <div class="eyebrow reveal">Pricing</div>
      <h1 class="reveal">Ways to work <span class="grad-text">with us</span></h1>
      <p class="lead reveal">Every client needs a different mix, so we don't sell fixed bundles. Choose the way of working that fits and we'll shape the plan with you on a strategy call. Prices are starting points and exclude VAT.</p>
    </div>
  </section>
  <section class="solid" style="padding-top:0">
    <div class="wrap">
      <div class="pkg-grid">
{chr(10).join(html_cards)}
      </div>
      <p class="pkg-note reveal">Larger partnerships are quoted after a strategy call.</p>
      <div class="addons reveal">
        <h2>Add to any partnership</h2>
        <div class="tags">{tags}</div>
      </div>
      <ul class="notes reveal">
        <li>Ad spend is paid by you, directly to TikTok, Meta, YouTube or Google. We recommend at least {P_AD_MIN} a month so the platforms have enough data to find good leads.</li>
        <li>Studio hire is quoted on request until the Success Studios website is live.</li>
      </ul>
      <div class="terms reveal">
        <h2>Terms</h2>
        <ul>
          <li>Monthly partnerships run for a minimum of 6 months, billed monthly in advance. For some campaigns we agree a 3-month pilot first.</li>
          <li>We film anywhere in South Africa. Travel outside Gauteng is quoted per project.</li>
          <li>All prices exclude VAT.</li>
        </ul>
      </div>
    </div>
  </section>
{testimonials(p)}
{faq_html(p, FAQ)}
{ask_ai(p)}
{closing(p)}
</main>'''
    page('pricing.html', 'Pricing: Ways to Work With Us | Success Media',
         f'Monthly content partnerships from {P_CONTENT} excluding VAT, growth partnerships with paid ads, and once-off projects.',
         'pricing', body, [faq_ld(FAQ), crumbs_ld([('Pricing', 'pricing.html')])])

# ------------------------------------------------------------------ Work
def page_work():
    p = ''
    fbtns = ''.join(f'<button type="button" class="chip{" is-on" if f == "All" else ""}" data-filter="{e(f)}">{e(f)}</button>' for f in FILTERS)
    ibtns = ''.join(f'<button type="button" class="chip ind" data-industry="{e(i)}">{e(i)}</button>' for i in INDUSTRIES)
    cards = '\n'.join(case_card(c, p) for c in CASES)
    wall = ''.join(f'<div class="wall-item">{logo_html(k, p, "lg")}</div>' for k, n, f in LOGOS)
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Work', None)])}
      <div class="eyebrow reveal">Our work</div>
      <h1 class="reveal">Work that moved <span class="grad-text">the numbers</span></h1>
      <p class="lead reveal">A selection of what we've made for brands from Red Bull to the business down the road.</p>
      <div class="hero-ctas2 reveal"><span class="magnetic" data-magnetic><a class="btn btn-gold" href="{PORTFOLIO}" target="_blank" rel="noopener">View the full portfolio {ARR}</a></span></div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="filters reveal" role="group" aria-label="Filter by service">{fbtns}</div>
      <div class="filters inds reveal" role="group" aria-label="Filter by industry">{ibtns}</div>
      <div class="cases" id="cases">
{cards}
      </div>
      <p class="no-match" hidden>No case studies match that filter yet. <button type="button" class="link" data-filter="All">Show all</button></p>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">Clients</div><h2 class="title">Brands we've made <span class="grad-text">content for</span></h2></div></div>
      <div class="logo-wall reveal">{wall}</div>
      <div class="partners reveal">
        <h3>Partners and recognition</h3>
        <div class="partner-row">
          <div class="partner"><img src="assets/logos/searchly.png" alt="Searchly logo" /><span>Search partner</span></div>
          <div class="partner"><span class="lg-txt">Civitas</span><span>Fastest-growing business award</span></div>
        </div>
      </div>
    </div>
  </section>
{ask_ai(p)}
{closing(p)}
</main>'''
    page('work.html', 'Our Work: Case Studies and Portfolio | Success Media',
         "Content we've made for Red Bull, Pick n Pay, MINI, ASUS, Universal Studios and growing South African businesses.",
         'work', body, [crumbs_ld([('Work', 'work.html')])])

# ------------------------------------------------------------------ About
def page_about():
    p = ''
    tl = '\n'.join(f'        <div class="tl reveal"><b>{y}</b><p>{e(t)}</p></div>' for y, t in TIMELINE)
    team = '\n'.join(f'''        <div class="member reveal"><div class="ph" aria-hidden="true">{"".join(w[0] for w in n.split()[:2])}</div><h3>{e(n)}</h3><p>{e(r)}</p></div>'''
                     for n, r in TEAM)
    facts = ''.join(f'<li>{e(f)}</li>' for f in FACTS)
    people = [{'@context': 'https://schema.org', '@type': 'Person', 'name': n, 'jobTitle': r, 'worksFor': {'@id': ORG_ID, '@type': 'Organization', 'name': 'Success Media'}}
              for n, r in TEAM]
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('About', None)])}
      <div class="eyebrow reveal">About us</div>
      <h1 class="reveal">We learned what works by doing it <span class="grad-text">for ourselves first</span></h1>
      <p class="lead reveal">Before Success Media made content for anyone else, our CEO grew his own YouTube channel from nothing to 60,000+ followers and millions of organic views. We run every client's content the same way: test, measure, do more of what works.</p>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap story">
      <div>
        <div class="eyebrow reveal">Our story</div>
        <h2 class="title reveal">Our story</h2>
        <div class="prose reveal" style="margin-top:24px">
          <p>Mikal Subramoney started The Success Equation in 2023, a financial literacy channel that became one of the fastest organically grown YouTube channels in South Africa. Businesses started asking how he did it. In February 2024 he and Muhammad Shaik founded Success Media to do it for them. Today we are a core team of five with our own studio, Success Studios, and a network of 45 freelancers across South Africa, making content for national brands and growing local businesses.</p>
          <p>The Success Equation is still our test lab. We try new formats on our own audience before we use them for clients.</p>
        </div>
      </div>
      <div class="shot reveal"><img src="assets/img/about-laptop.png" alt="The Success Equation YouTube channel, our CEO's own channel, on a laptop" loading="lazy" /></div>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">Timeline</div><h2 class="title">Our <span class="grad-text">journey</span></h2></div></div>
      <div class="timeline five">
{tl}
      </div>
      <div class="stats" style="margin-top:80px">
        <div class="stat reveal"><div class="big" data-count="60000" data-suffix="+">60,000+</div><p>followers on our CEO's own channel</p></div>
        <div class="stat reveal"><div class="big" data-count="45" data-suffix="">45</div><p>freelancers across South Africa</p></div>
        <div class="stat reveal"><div class="big" data-count="1000" data-suffix="%">1,000%</div><p>revenue growth, recognised by Civitas</p></div>
      </div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">People</div><h2 class="title">The <span class="grad-text">team</span></h2></div></div>
      <div class="team">
{team}
      </div>
      <p class="team-note reveal">Plus a network of 45 trusted freelancers across South Africa.</p>
    </div>
  </section>
  <section class="solid">
    <div class="wrap">
      <div class="s-head"><div class="reveal"><div class="eyebrow">How we work</div><h2 class="title">How we <span class="grad-text">work</span></h2></div></div>
      <div class="features">
        <article class="feature reveal"><span class="n">01</span><h3>Strategy before cameras.</h3><p>We plan around how you sell, not around what is trending.</p></article>
        <article class="feature reveal"><span class="n">02</span><h3>Proof over promises.</h3><p>You get a live dashboard and a monthly report, not just a views count.</p></article>
        <article class="feature reveal"><span class="n">03</span><h3>One team.</h3><p>The people who plan your content are the people who make it.</p></article>
      </div>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap two-col">
      <div class="reveal">
        <div class="eyebrow">Recognition</div>
        <h2 class="title">Recognition</h2>
        <ul class="ticks-list big">
          <li>Civitas award for fastest-growing business</li>
          <li>Civitas network member</li>
          <li>Our CEO has spoken at LeadeRex and Civitas</li>
        </ul>
      </div>
      <div class="reveal">
        <div class="eyebrow">Facts</div>
        <h2 class="title">Success Media in brief</h2>
        <ul class="facts">{facts}</ul>
      </div>
    </div>
  </section>
{ask_ai(p)}
{closing(p)}
</main>'''
    page('about.html', 'About Success Media | Johannesburg Content Agency',
         'Founded in 2024. A core team of five, 45 freelancers across South Africa and our own studio, Success Studios.',
         'about', body, [crumbs_ld([('About', 'about.html')])] + people)

# ------------------------------------------------------------------ Contact
def sel(name, label, opts, req=True, placeholder='Choose one'):
    o = ''.join(f'<option>{e(x)}</option>' for x in opts)
    return (f'<label class="fld"><span>{e(label)}{"" if req else " <i>(optional)</i>"}</span>'
            f'<select name="{name}" aria-label="{e(label)}"{" required" if req else ""}><option value="" disabled selected>{placeholder}</option>{o}</select></label>')

def inp(name, label, typ='text', req=True, auto=''):
    a = f' autocomplete="{auto}"' if auto else ''
    return f'<label class="fld"><span>{e(label)}{"" if req else " <i>(optional)</i>"}</span><input type="{typ}" name="{name}"{a}{" required" if req else ""} /></label>'

def page_contact():
    p = ''
    maps = 'https://www.google.com/maps?q=' + urllib.parse.quote_plus(ADDRESS_LINE + ', South Africa') + '&output=embed'
    form = f'''<form class="lead-form" id="leadForm" novalidate>
              <label class="hp" aria-hidden="true">Leave this empty<input type="text" name="fax" tabindex="-1" autocomplete="off" /></label>
              <div class="row2">{inp('name', 'Name', auto='name')}{inp('company', 'Company', auto='organization')}</div>
              <div class="row2">{inp('email', 'Email', 'email', auto='email')}{inp('whatsapp', 'WhatsApp number', 'tel', auto='tel')}</div>
              {inp('website', 'Website or Instagram', req=False, auto='url')}
              {sel('need', 'What do you need?', ['Monthly content', 'Content plus paid ads and leads', 'Video production project', 'Podcast or studio booking', 'E-commerce product content', 'Influencer campaign', 'Not sure yet'])}
              {sel('budget', 'Monthly marketing budget', ['Under R5,000', 'R5,000 to R12,500', 'R12,500 to R25,000', 'R25,000 to R50,000', 'Over R50,000', 'Once-off project'])}
              <p class="budget-msg" id="budgetMsg" hidden>Our monthly partnerships start at R5,000. We can still help with a once-off project or a studio booking, so tell us what you need below.</p>
              {sel('start', 'When do you want to start?', ['This month', 'Next month', 'In 2 to 3 months', 'Just researching'])}
              {inp('worth', 'What is a new customer worth to you?', req=False)}
              {sel('heard', 'How did you hear about us?', ['Google', 'ChatGPT or another AI assistant', 'Instagram', 'TikTok', 'LinkedIn', 'Referral', 'Civitas', 'Other'], req=False)}
              <label class="consent"><input type="checkbox" name="consent" required /><span>I agree that Success Media may contact me about my enquiry. See our <a href="privacy.html">privacy policy</a>.</span></label>
              <p class="form-error" id="formError" role="alert" hidden></p>
              <button class="btn btn-gold" type="submit">Send my enquiry {ARR}</button>
            </form>
            <div class="form-done" id="formDone" hidden role="status"></div>'''
    body = f'''<main>
  <section class="contact">
    <div class="wrap grid">
      <div>
        {crumbs(p, [('Contact', None)])}
        <div class="eyebrow reveal">Contact us</div>
        <h1 class="reveal">Let's map your <span class="grad-text">content funnel</span></h1>
        <p class="lead reveal">Tell us about your business and what a new customer is worth to you. We reply within one working day with ideas and a time for a strategy call.</p>
        <div class="info">
          <a class="info-card reveal" id="book" href="{BOOKING}" target="_blank" rel="noopener" data-track="booking">
            <span class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></span>
            <span><small>30 minutes, no cost</small><b class="gold">Book a strategy call</b></span>
          </a>
          <a class="info-card reveal" href="{WHATSAPP}" target="_blank" rel="noopener">
            <span class="ico"><svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.5A8 8 0 1 1 21 12z"/></svg></span>
            <span><small>Quick questions</small><b>WhatsApp us</b></span>
          </a>
          <a class="info-card reveal" href="tel:{PHONE_TEL}">
            <span class="ico"><svg viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg></span>
            <span><small>Call</small><b>{PHONE}</b></span>
          </a>
          <a class="info-card reveal" href="mailto:{EMAIL}">
            <span class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></span>
            <span><small>Email</small><b>{EMAIL}</b></span>
          </a>
        </div>
      </div>

      <div id="message" class="reveal">
        <div class="window">
          <div class="window-in">
            <div class="bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><b>Tell us about your business</b></div>
            {form}
          </div>
        </div>
      </div>
    </div>
  </section>
  <section class="solid studio-sec" id="studio">
    <div class="wrap studio">
      <div class="reveal">
        <div class="eyebrow">Studio</div>
        <h2 class="title">Success <span class="grad-text">Studios</span></h2>
        <p class="addr-big">{"<br />".join(ADDRESS[:3])}, {ADDRESS[3]}</p>
        <p class="lead">Monday to Friday, 08:00 to 17:00. Weekend shoots by booking.</p>
        <p class="lead">Based in Johannesburg. We film anywhere in South Africa.</p>
        <div class="hero-ctas2"><a class="btn btn-ghost" href="https://www.google.com/maps/search/?api=1&amp;query={urllib.parse.quote_plus(ADDRESS_LINE)}" target="_blank" rel="noopener">Open in Google Maps {ARR}</a></div>
      </div>
      <div class="map reveal"><iframe title="Map showing Success Studios, {e(ADDRESS_LINE)}" src="{maps}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    </div>
  </section>
</main>'''
    page('contact.html', 'Book a Strategy Call | Success Media',
         'Tell us about your business and book a 30-minute strategy call, or WhatsApp us on 074 696 6058.', 'contact', body,
         [crumbs_ld([('Contact', 'contact.html')])])

# ------------------------------------------------------------------ Privacy
def page_privacy():
    p = ''
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Privacy policy', None)])}
      <div class="eyebrow reveal">Privacy</div>
      <h1 class="reveal">Privacy <span class="grad-text">policy</span></h1>
      <p class="lead reveal">How Success Media collects and uses your personal information, under the Protection of Personal Information Act (POPIA).</p>
    </div>
  </section>
  <section class="solid light">
    <div class="wrap">
      <div class="prose policy reveal">
        <p><strong>Who we are.</strong> {LEGAL} {ADDRESS_LINE}. You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a> or on {PHONE}.</p>
        <h2>What we collect</h2>
        <p>When you send an enquiry, we collect what you type into the form: your name, company, email address, WhatsApp number, website or Instagram, what you need, your monthly marketing budget, when you want to start, what a new customer is worth to you, and how you heard about us. When you message, call or book a call with us, we keep the details you share.</p>
        <p>If you accept cookies, our website also uses analytics and advertising tools (Google Analytics, Meta, TikTok and LinkedIn) that record how visitors use the site, for example which pages were viewed and which buttons were clicked. See Cookies, below.</p>
        <h2>Why we collect it</h2>
        <p>We use your details to reply to your enquiry, to arrange and prepare for a strategy call, to send you a quote, and to deliver work if you become a client. We use website analytics to see which pages and adverts bring in enquiries, so we can improve them.</p>
        <h2>Who sees it</h2>
        <p>Your enquiry is seen by the Success Media team who handle new clients. We store it in our email and our leads records. We use trusted service providers to receive form submissions, send replies and run analytics; they process your details only for us. We do not sell your personal information.</p>
        <h2>How long we keep it</h2>
        <p>We keep enquiry details for as long as we need them to deal with your enquiry and any work that follows, and as required by law. After that we delete them.</p>
        <h2>Your rights</h2>
        <p>You may ask us what personal information we hold about you, ask us to correct it, or ask us to delete it. You may also object to us contacting you. Email our Information Officer at <a href="mailto:{EMAIL}">{EMAIL}</a> with the subject "Privacy request" and we will respond within 30 days.</p>
        <p>If you are not happy with how we handled your information, you may complain to the Information Regulator of South Africa at <a href="https://inforegulator.org.za" target="_blank" rel="noopener">inforegulator.org.za</a>.</p>
        <h2 id="cookies">Cookies</h2>
        <p>Cookies are small files a website saves in your browser. When you first visit, we ask whether you accept cookies. We load the analytics and advertising tools below only if you press Accept. If you press Decline, none of them load. We remember your choice in your browser, and you can change it at any time with the "Cookie settings" link at the bottom of every page.</p>
        <div class="tbl-wrap"><table class="cookie-tbl">
          <thead><tr><th>Tool</th><th>What it does</th><th>Cookies</th><th>How long they last</th></tr></thead>
          <tbody>
            <tr><td>Google Analytics 4 (Google)</td><td>Counts visits and shows which pages, buttons and adverts bring in enquiries</td><td>_ga, _ga_*</td><td>Up to 2 years</td></tr>
            <tr><td>Meta Pixel (Facebook and Instagram)</td><td>Measures which Facebook and Instagram adverts lead to enquiries, and lets us show adverts to people who visited</td><td>_fbp, _fbc</td><td>Up to 90 days</td></tr>
            <tr><td>TikTok Pixel</td><td>Measures which TikTok adverts lead to enquiries, and lets us show adverts to people who visited</td><td>_ttp</td><td>Up to 13 months</td></tr>
            <tr><td>LinkedIn Insight Tag</td><td>Measures which LinkedIn adverts lead to enquiries, and lets us show adverts to people who visited</td><td>li_sugr, bcookie, lidc, UserMatchHistory, AnalyticsSyncHistory</td><td>Up to 1 year</td></tr>
          </tbody>
        </table></div>
        <p>These providers may process information outside South Africa, under their own privacy policies. Two small settings are kept in your browser without cookies: your cookie choice, and the advertising campaign that brought you to the site (if any), which is sent with an enquiry so we know which adverts work. The campaign is forgotten when you close the browser.</p>
        <h2>Information Officer</h2>
        <p>Our Information Officer under POPIA is Mikal Subramoney, CEO.<br />Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br />Phone: {PHONE}<br />Address: {ADDRESS_LINE}</p>
        <h2>Changes</h2>
        <p>We may update this policy. The latest version is always on this page.</p>
      </div>
    </div>
  </section>
</main>'''
    page('privacy.html', 'Privacy Policy | Success Media', 'How Success Media collects, uses and protects your personal information under POPIA.',
         '', body, [crumbs_ld([('Privacy policy', 'privacy.html')])])

# ------------------------------------------------------------------ Insights
def page_insights():
    p = ''
    body = f'''<main>
  <section class="page-hero">
    <div class="wrap">
      {crumbs(p, [('Insights', None)])}
      <div class="eyebrow reveal">Insights</div>
      <h1 class="reveal">Insights</h1>
      <p class="lead reveal">New posts are on the way: practical guides on video production costs, podcast studios, content funnels and lead quality.</p>
      <div class="hero-ctas2 reveal">{btn_primary(p)}<a class="btn btn-ghost" href="work.html">{CTA_WORK[0]}</a></div>
    </div>
  </section>
{closing(p)}
</main>'''
    page('blog.html', 'Insights | Success Media', 'Practical guides on video production, content funnels and lead generation from Success Media.', '', body,
         [crumbs_ld([('Insights', 'blog.html')])])

def page_404():
    p = '/success-media-website/' if PREVIEW else '/'   # 404.html is served for any missing path, so links must be absolute
    body = f'''<main>
  <section class="nf">
    <div>
      <div class="code grad-text reveal">404</div>
      <h1 class="reveal" style="font-size:clamp(28px,4vw,48px);color:#fff;letter-spacing:-.03em;margin-top:10px">This shot didn't make the final cut.</h1>
      <p class="lead reveal" style="margin:16px auto 0;text-align:center">The page you're looking for has moved or doesn't exist.</p>
      <div class="hero-ctas2 reveal" style="justify-content:center"><span class="magnetic" data-magnetic><a class="btn btn-gold" href="{p}index.html">Back to home {ARR}</a></span><a class="btn btn-ghost" href="{p}work.html">{CTA_WORK[0]}</a></div>
    </div>
  </section>
</main>'''
    write('404.html', head('Page not found | Success Media', 'This page could not be found.', '404.html', p) + nav(p, '') + body + footer(p))

# ------------------------------------------------------------------ home page blocks
def home_blocks():
    p = ''
    return {
        'HEAD': meta('Video and Content Agency in Johannesburg | Success Media',
                     'We plan content around how your business sells, produce it in our studio or anywhere in South Africa, and run the ads that turn it into leads.',
                     'index.html', p, [org_ld(), faq_ld(FAQ)]) + f'\n<link rel="stylesheet" href="assets/content.css?v={V}" />',
        'NAV': nav(p, '', home=True),
        'LOGOS': logo_strip(p),
        'SERVICES': '\n'.join(svc_card(g, p, True) for g in GROUPS),
        'HOW': how_it_works(home=True),
        'TESTIMONIALS': testimonials(p, home=True),
        'FAQ': faq_html(p, FAQ, home=True),
        'ASKAI': ask_ai(p, home=True),
        'CTA': closing(p, home=True),
        'FOOTER': footer(p, home=True, scripts=False) + f'\n<script src="assets/content.js?v={V}" defer></script>',
    }

def inject_home():
    path = os.path.join(ROOT, 'index.html'); s = open(path, encoding='utf-8').read()
    for k, v in home_blocks().items():
        pat = re.compile(rf'(<!--@{k}-->)(.*?)(<!--/@{k}-->)', re.S)
        if not pat.search(s): sys.exit(f'index.html is missing the <!--@{k}--> marker')
        s = pat.sub(lambda m: m.group(1) + '\n' + v + '\n' + m.group(3), s)
    open(path, 'w', encoding='utf-8').write(s); print('updated index.html blocks')

# ------------------------------------------------------------------ SEO files
def seo_files():
    pages = ['index.html', 'work.html', 'services.html'] + [f'services/{s["slug"]}.html' for s in SERVICES] + \
            ['pricing.html', 'about.html', 'contact.html', 'privacy.html']
    urls = '\n'.join(f'  <url><loc>{SITE}{CANON[r]}</loc></url>' for r in pages)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    write('robots.txt', f'''# Every crawler is welcome, including AI crawlers.
User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: {SITE}/sitemap.xml
''')
    links = '\n'.join(f'- [{t}]({SITE}{CANON[r]}): {d}' for t, r, d in [
        ('Home', 'index.html', 'what we do, client results, how it works, FAQ'),
        ('Work', 'work.html', 'case studies and client logos'),
        ('Services', 'services.html', 'all six service groups'),
        ('Pricing', 'pricing.html', 'ways to work with us and starting prices'),
        ('About', 'about.html', 'our story, team and facts'),
        ('Contact', 'contact.html', 'book a strategy call, WhatsApp, studio address'),
    ] + [(s['name'], f'services/{s["slug"]}.html', GRP[s['group']]['line']) for s in SERVICES])
    facts = '\n'.join(f'- {f}' for f in FACTS)
    write('llms.txt', f'''# Success Media

> {POSITIONING}

## Facts

{facts}

## Pages

{links}
''')

def service_faqs_doc():
    """docs/service-faqs.md: all service page FAQs in one place, for Mikal to review."""
    out = ['# Service page FAQs', '',
           'All FAQs on the eight service pages, grouped by page, for review in one sitting. They are written from facts in the brief and follow these rules:', '',
           '- The only prices are the starting prices: R5,000 a month, and R8,500 a month plus ad spend.',
           '- No video counts, turnaround times or promised results.',
           '- Only client names the brief approves.',
           '- No em dashes or en dashes.',
           '- Two or three sentences each.', '',
           'To change an answer, edit it in _build/content.py (SERVICES, faq) and run `python3 _build/build.py`. This file is rebuilt at the same time.', '']
    n = 0
    for s in SERVICES:
        out += [f'## {s["name"]}', '', f'Page: services/{s["slug"]}.html', '']
        for q, a in s['faq']:
            n += 1
            out += [f'**{n}. {q}**', '', a, '']
    write('docs/service-faqs.md', '\n'.join(out))

if __name__ == '__main__':
    page_services()
    for s in SERVICES: page_service(s)
    page_pricing(); page_work(); page_about(); page_contact(); page_privacy(); page_insights(); page_404()
    inject_home()
    seo_files()
    service_faqs_doc()
