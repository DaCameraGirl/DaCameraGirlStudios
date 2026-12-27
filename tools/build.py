#!/usr/bin/env python3
"""Builds the static site from tools/projects.json. Standard library only.

    python tools/build.py

Writes index.html, projects/<slug>/index.html, 404.html and sitemap.xml at the repository root.
The output is committed; the server only serves files.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://dacameragirlstudios.com"
NAME = "DaCameraGirl Software Studios"
DESC = ("DaCameraGirl Software Studios designs and builds web applications, AI agent systems, "
        "creative AI tools and mobile apps, and runs them on its own infrastructure.")
YEAR = 2026
e = html.escape

LOGO = ('<svg class="mark" viewBox="0 0 48 48" aria-hidden="true" focusable="false">'
        '<rect x="5" y="13" width="38" height="26" rx="7"/><circle cx="24" cy="26" r="7.5"/>'
        '<rect x="15.5" y="8" width="11" height="6.5" rx="2.4"/><circle class="dot" cx="36" cy="19" r="1.6"/></svg>')


def page(path, title, desc, body, og_image="/assets/img/og.png"):
    depth = path.count("/") - (1 if path.endswith("/") else 0)
    canonical = SITE + path
    full_title = title if title == NAME else f"{title} | {NAME}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0a1024">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="{NAME}, home">{LOGO}<span class="brand-text"><span class="b1">DaCameraGirl</span><span class="b2">Software Studios</span></span></a>
    <nav aria-label="Main">
      <a href="/#work">Work</a>
      <a href="/#capabilities">Capabilities</a>
      <a href="/#approach">Approach</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap foot-grid">
    <div><a class="brand small" href="/">{LOGO}<span class="brand-text"><span class="b1">DaCameraGirl</span><span class="b2">Software Studios</span></span></a>
    <p class="muted">Independent software and AI development studio.</p></div>
    <nav aria-label="Projects" class="foot-links"><p class="label">Projects</p>
      {''.join(f'<a href="/projects/{p["slug"]}/">{e(p["name"])}</a>' for p in PROJECTS)}
    </nav>
  </div>
  <div class="wrap fine"><p>&copy; {YEAR} {NAME}. No trackers, no advertising networks.</p></div>
</footer>
</body>
</html>
"""


def shot(p, cls="shot", eager=False):
    s = p["slug"]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="{cls}"><img src="/assets/img/{s}-1440.webp" srcset="/assets/img/{s}-720.webp 720w, '
            f'/assets/img/{s}-1440.webp 1440w" sizes="(min-width: 1100px) 640px, 92vw" width="1440" height="900" '
            f'{load} decoding="async" alt="Screenshot of {e(p["name"])}"></figure>')


def home():
    cards = []
    for i, p in enumerate(PROJECTS):
        cards.append(f"""
    <article class="showcase{' flip' if i % 2 else ''}">
      {shot(p, eager=(i == 0))}
      <div class="copy">
        <p class="kicker">{e(p["kind"])}</p>
        <h3>{e(p["name"])}</h3>
        <p class="tag">{e(p["tagline"])}</p>
        <p>{e(p["summary"])}</p>
        <div class="actions">
          <a class="btn" href="/projects/{p['slug']}/">Read the case study</a>
          <a class="link" href="{p['url']}">{e(p['cta'])} <span aria-hidden="true">&rarr;</span></a>
        </div>
      </div>
    </article>""")
    caps = [
        ("Web applications", "Full products for families and everyday use, from planning tools to account systems, built to stay fast and private."),
        ("AI agent systems", "Cooperating agents with shared, auditable memory, designed so every decision can be traced."),
        ("Creative AI", "Guided tools that turn a few choices into finished song concepts with artwork."),
        ("Mobile apps", "Camera-first iOS and Android apps designed to work offline."),
        ("Self-hosted infrastructure", "Our own servers, release pipeline and automated checks, with health monitoring and rollback for every site."),
    ]
    capgrid = "".join(f'<div class="cap"><span class="cap-n">{i+1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
                      for i, (t, d) in enumerate(caps))
    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Software &amp; AI development studio</p>
      <h1>Thoughtful software, <em>engineered</em> to last.</h1>
      <p class="lede">DaCameraGirl Software Studios designs and builds web applications, AI agent systems, creative AI tools and mobile apps, and runs them on infrastructure we operate ourselves.</p>
      <div class="actions"><a class="btn gold" href="#work">Explore our work</a><a class="link light" href="#capabilities">What we do <span aria-hidden="true">&rarr;</span></a></div>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="stack s3">{shot(PROJECTS[2], cls="mini")}</div>
      <div class="stack s2">{shot(PROJECTS[1], cls="mini")}</div>
      <div class="stack s1">{shot(PROJECTS[0], cls="mini", eager=True)}</div>
    </div>
  </div>
  <div class="wrap facts">
    <div><strong>4</strong><span>public projects</span></div>
    <div><strong>3</strong><span>live applications</span></div>
    <div><strong>0</strong><span>third-party trackers</span></div>
    <div><strong>1</strong><span>mobile app in development</span></div>
  </div>
</section>

<section id="studio" class="studio">
  <div class="wrap narrow">
    <p class="eyebrow dark">The studio</p>
    <h2>Small studio. Complete products.</h2>
    <p class="big">We take ideas from first sketch to a running service: product design, engineering, AI, testing and operations under one roof. Each project here is real software that people can open today, or, for Shark Tooth Finder, a phone app nearing release.</p>
  </div>
</section>

<section id="work" class="work">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow dark">Selected work</p><h2>Projects</h2></div>
    {''.join(cards)}
  </div>
</section>

<section id="capabilities" class="caps">
  <div class="wrap">
    <div class="section-head light"><p class="eyebrow">Capabilities</p><h2>What we build</h2></div>
    <div class="cap-grid">{capgrid}</div>
  </div>
</section>

<section id="approach" class="approach">
  <div class="wrap three">
    <div><h3>Self-hosted</h3><p>Our applications run on servers we operate, with health checks, verified backups and one-step rollback.</p></div>
    <div><h3>Private by design</h3><p>No trackers or advertising networks on our sites. Our apps collect what they need and nothing more.</p></div>
    <div><h3>Tested before release</h3><p>Every change passes automated checks before it ships, and every release is verified after it goes live.</p></div>
  </div>
</section>
"""
    return page("/", NAME, DESC, body)


def project(p, i):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    feats = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in p["features"])
    paras = "".join(f"<p>{e(x)}</p>" for x in p["body"])
    stack = "".join(f"<li>{e(x)}</li>" for x in p["stack"])
    body = f"""
<section class="case-hero">
  <div class="wrap">
    <p class="crumbs"><a href="/#work">Work</a> <span aria-hidden="true">/</span> {e(p["name"])}</p>
    <p class="eyebrow">{e(p["kind"])}</p>
    <h1>{e(p["name"])}</h1>
    <p class="lede">{e(p["tagline"])}</p>
    <div class="actions"><a class="btn gold" href="{p['url']}">{e(p['cta'])}</a><span class="status">{e(p["status"])}</span></div>
  </div>
  <div class="wrap">{shot(p, cls="case-shot", eager=True)}</div>
</section>
<section class="case-body">
  <div class="wrap case-grid">
    <div class="prose"><h2>Overview</h2>{paras}</div>
    <aside class="meta"><p class="label">Built with</p><ul>{stack}</ul>
      <p class="label">Status</p><p>{e(p["status"])}</p>
      <p class="label">Visit</p><p><a href="{p['url']}">{e(p['url'].split('//')[1].rstrip('/'))}</a></p></aside>
  </div>
  <div class="wrap"><h2 class="feat-title">Highlights</h2><ul class="feats">{feats}</ul></div>
  <div class="wrap next"><a href="/projects/{nxt['slug']}/"><span class="label">Next project</span><span class="next-name">{e(nxt['name'])} <span aria-hidden="true">&rarr;</span></span></a></div>
</section>
"""
    return page(f"/projects/{p['slug']}/", p["name"], f"{p['name']}: {p['summary']}", body)


def not_found():
    body = """
<section class="case-hero nf"><div class="wrap narrow"><p class="eyebrow">404</p><h1>This page is not here.</h1>
<p class="lede">The address may have changed. Our projects are one click away.</p>
<div class="actions"><a class="btn gold" href="/">Back to the studio</a></div></div></section>"""
    return page("/404.html", "Page not found", "This page could not be found.", body)


def write(rel, text):
    full = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


PROJECTS = json.load(open(os.path.join(ROOT, "tools", "projects.json"), encoding="utf-8"))["projects"]

if __name__ == "__main__":
    write("index.html", home())
    for i, p in enumerate(PROJECTS):
        write(f"projects/{p['slug']}/index.html", project(p, i))
    write("404.html", not_found())
    urls = ["/"] + [f"/projects/{p['slug']}/" for p in PROJECTS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("built", len(urls), "pages")
