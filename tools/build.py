#!/usr/bin/env python3
"""Builds the static site from tools/projects.json. Standard library only.

    python tools/build.py                 production pages at the repository root (clean URLs)
    python tools/build.py --preview DIR   a self-contained copy with relative links, for private review

New approved releases are added in tools/projects.json; categories and the gallery follow from the data.
"""
import html, json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://dacameragirlstudios.com"
NAME = "DaCameraGirl Studios"
YEAR = 2026
UPDATED = "December 27, 2026"
e = html.escape

DATA = json.load(open(os.path.join(ROOT, "tools", "projects.json"), encoding="utf-8"))
PROJECTS, CATS, F = DATA["projects"], DATA["categories"], DATA["founder"]
CAT = {c["id"]: c for c in CATS}
CONTACT = DATA.get("contact") or {}
STAGES = {"live": "Live product", "published": "Published experience",
          "development": "In development", "upcoming": "Upcoming release"}
EXTRA = False  # True when private preview projects are merged in (never in production)
DESC = (f"{NAME} is the software and creative technology studio of {F['name']}: consumer applications, "
        "agentic AI, games, interactive experiences and the infrastructure that runs them.")

LOGO = ('<svg class="mark" viewBox="0 0 48 48" aria-hidden="true" focusable="false">'
        '<rect x="5" y="13" width="38" height="26" rx="7"/><circle cx="24" cy="26" r="7.5"/>'
        '<rect x="15.5" y="8" width="11" height="6.5" rx="2.4"/><circle class="dot" cx="36" cy="19" r="1.6"/></svg>')
GH = ('<svg class="gh" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')

PREVIEW = False


def stage(p):
    return STAGES[p["stage"]]
CUR = "/"  # path of the page being rendered


def u(target):
    """URL for a site path. Production: clean absolute paths. Preview: relative paths ending in index.html."""
    if not PREVIEW:
        return target
    path, _, frag = target.partition("#")
    depth = CUR.strip("/").count("/") + 1 if CUR.strip("/") and CUR.endswith("/") else 0
    rel = "../" * depth + path.lstrip("/")
    if rel == "" or rel.endswith("/"):
        rel += "index.html"
    return rel + ("#" + frag if frag else "")


def wordmark():
    return '<span class="brand-text"><span class="b1">DaCameraGirl</span><span class="b2">Studios</span></span>'


def page(path, title, desc, body, og_image="/assets/img/og.png"):
    global CUR
    CUR = path
    canonical = SITE + path
    full_title = title if title == NAME else f"{title} | {NAME}"
    nav = [("/#work", "Work"), ("/#capabilities", "Capabilities"), ("/founder/", "Founder")]
    current = ' aria-current="page"'
    navhtml = "".join(f'<a href="{u(h)}"{current if h == path else ""}>{t}</a>' for h, t in nav)
    proj_links = "".join(f'<a href="{u("/projects/" + p["slug"] + "/")}">{e(p["name"])}</a>' for p in PROJECTS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(F['name'])}">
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
<meta property="og:image:alt" content="{NAME}, founded by {e(F['name'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{u('/favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="{u('/assets/img/favicon-32.png')}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{u('/assets/img/apple-touch-icon.png')}">
<link rel="stylesheet" href="{u('/assets/css/site.css')}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{'<div class="ribbon">Private preview, not public. Projects marked &ldquo;Private preview&rdquo; are not approved for publication.</div>' if EXTRA else ''}
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="{u('/')}" aria-label="{NAME}, home">{LOGO}{wordmark()}</a>
    <nav aria-label="Main">{navhtml}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap foot-grid">
    <div class="creator">
      <a class="brand small" href="{u('/')}">{LOGO}{wordmark()}</a>
      <p class="credit">Created by <a href="{u('/founder/')}">{e(F['name'])}</a><span>{e(F['title'])}, {NAME}</span></p>
      <p><a class="ghlink" href="{F['github']}">{GH}github.com/DaCameraGirl</a></p>
    </div>
    <nav aria-label="Projects" class="foot-links"><p class="label">Projects</p>{proj_links}</nav>
    <nav aria-label="Studio" class="foot-links"><p class="label">Studio</p>
      <a href="{u('/founder/')}">Meet the founder</a><a href="{u('/#capabilities')}">Capabilities</a>
      <a href="{u('/privacy/')}">Privacy</a><a href="{u('/terms/')}">Terms</a></nav>
  </div>
  <div class="wrap fine"><p>&copy; {YEAR} {e(F['name'])}. {NAME} is the studio name under which {e(F['name'])} publishes her work. No trackers, no advertising.</p></div>
</footer>
</body>
</html>
"""


def shot(p, cls="shot", eager=False, sizes="(min-width: 1100px) 640px, 92vw"):
    s = p["slug"]
    if p.get("image") is False:
        return (f'<figure class="{cls} ph" aria-hidden="true">{LOGO}<span>{e(CAT[p["category"]]["title"])}</span>'
                f'<span class="ph-note">{e(p.get("image_note", "Screenshot to come"))}</span></figure>')
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="{cls}"><img src="{u("/assets/img/" + s + "-1440.webp")}" '
            f'srcset="{u("/assets/img/" + s + "-720.webp")} 720w, {u("/assets/img/" + s + "-1440.webp")} 1440w" '
            f'sizes="{sizes}" width="1440" height="900" {load} decoding="async" alt="Screenshot of {e(p["name"])}"></figure>')


def portrait(big=False):
    cls = "portrait big" if big else "portrait"
    if F.get("portrait"):
        small = F["portrait"].replace("-800.", "-400.")
        return (f'<figure class="{cls}"><img src="{u(F["portrait"])}" srcset="{u(small)} 400w, {u(F["portrait"])} 800w" '
                f'sizes="(min-width: 900px) 380px, 260px" width="800" height="1000" '
                f'alt="Portrait of {e(F["name"])}, {e(F["title"])}, {NAME}"></figure>')
    # Placeholder frame until Angela provides and approves a photograph.
    return f'<figure class="{cls} placeholder" aria-hidden="true"><span class="mono">AHN</span></figure>'


def capabilities():
    cards = []
    for i, c in enumerate(CATS):
        ps = [p for p in PROJECTS if p["category"] == c["id"]]
        foot = (" ".join(f'<a href="{u("/projects/" + p["slug"] + "/")}">{e(p["name"])}</a>' for p in ps)
                if ps else f'<span class="soon">{e(c.get("note", "Releases to come"))}</span>')
        cards.append(f'<div class="cap"><span class="cap-n">{i+1:02d}</span><h3>{e(c["title"])}</h3>'
                     f'<p>{e(c["text"])}</p><p class="cap-foot">{foot}</p></div>')
    return "".join(cards)


def gallery():
    """Grouped by the six capability categories, in their order; categories without projects are skipped."""
    out = []
    for c in CATS:
        ps = [p for p in PROJECTS if p["category"] == c["id"]]
        if not ps:
            continue
        tiles = "".join(f"""
      <a class="tile" href="{u('/projects/' + p['slug'] + '/')}">
        {shot(p, cls='tile-shot', sizes='(min-width: 900px) 400px, 92vw')}
        <span class="tile-body"><span class="badges"><span class="stage st-{p['stage']}">{e(stage(p))}</span>{'<span class="stage st-preview">Private preview</span>' if p.get('preview') else ''}</span>
        <span class="tile-name">{e(p['name'])}</span><span class="tile-kind">{e(p['kind'])}</span>
        <span class="tile-text">{e(p['summary'])}</span><span class="tile-more">Case study <span aria-hidden="true">&rarr;</span></span></span>
      </a>""" for p in ps)
        out.append(f'<div class="gal-group"><h3 class="gal-title">{e(c["title"])}</h3><div class="tiles">{tiles}</div></div>')
    return "".join(out)


def facts():
    """Every figure is counted from the project inventory; stages with no projects are left out."""
    names = {"live": ("live product", "live products"), "published": ("published experience", "published experiences"),
             "development": ("project in development", "projects in development"),
             "upcoming": ("upcoming release", "upcoming releases")}
    items = [(len(PROJECTS), "project" if len(PROJECTS) == 1 else "projects")]
    for k in STAGES:
        n = sum(1 for p in PROJECTS if p["stage"] == k)
        if n:
            items.append((n, names[k][n != 1]))
    used = len({p["category"] for p in PROJECTS})
    items.append((used, "area of practice" if used == 1 else "areas of practice"))
    return "".join(f"<div><strong>{n}</strong><span>{t}</span></div>" for n, t in items)


def contact_section():
    email = CONTACT.get("email")
    reach = (f'<a class="btn gold" href="mailto:{e(email)}">{e(email)}</a>' if email else
             f'<a class="btn gold" href="{F["github"]}">{GH} Contact through GitHub</a>')
    cards = "".join(f'<div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in CONTACT.get("topics", []))
    return f"""
<section id="contact" class="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <div class="section-head light"><p class="eyebrow">Contact</p><h2 id="contact-h">Work with the studio</h2>
    <p class="sub light">{e(CONTACT.get("intro", ""))}</p></div>
    <div class="three contact-grid">{cards}</div>
    <div class="actions">{reach}</div>
  </div>
</section>"""


def home():
    focus = " &middot; ".join(e(x) for x in F["focus"])
    featured = PROJECTS[:3]
    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Software &middot; AI &middot; Games &middot; Interactive experiences</p>
      <h1>Ideas, <em>engineered</em> into experiences.</h1>
      <p class="lede">{NAME} is the independent technology and creative studio of {e(F['name'])}. The studio designs, builds and runs consumer applications, intelligent systems and interactive digital experiences on its own infrastructure.</p>
      <div class="actions"><a class="btn gold" href="#work">Explore the work</a><a class="link light" href="{u('/founder/')}">Meet the founder <span aria-hidden="true">&rarr;</span></a></div>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="stack s3">{shot(featured[2], cls="mini")}</div>
      <div class="stack s2">{shot(featured[1], cls="mini")}</div>
      <div class="stack s1">{shot(featured[0], cls="mini", eager=True)}</div>
    </div>
  </div>
  <div class="wrap facts">{facts()}</div>
</section>

<section class="founder-intro" aria-labelledby="founder-h">
  <div class="wrap fi-grid">
    {portrait()}
    <div>
      <p class="eyebrow dark">Founder &amp; Creator</p>
      <h2 id="founder-h">{e(F['name'])}</h2>
      <p class="focus">{focus}</p>
      <p class="big">{e(F['name'])} founded {NAME} to bring software, artificial intelligence and creative direction together under one name. She leads every project from concept and design through engineering, testing and release, and her graduate studies are in Agentic AI Engineering.</p>
      <div class="actions"><a class="btn" href="{u('/founder/')}">Meet the founder</a><a class="link" href="{F['github']}">{GH} GitHub profile</a></div>
    </div>
  </div>
</section>

<section id="work" class="work">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow dark">Selected work</p><h2>Project gallery</h2>
    <p class="sub">Grouped by area of practice. Each opens a case study with its current release stage.</p></div>
    {gallery()}
  </div>
</section>

<section id="capabilities" class="caps">
  <div class="wrap">
    <div class="section-head light"><p class="eyebrow">Capabilities</p><h2>What the studio creates</h2></div>
    <div class="cap-grid">{capabilities()}</div>
  </div>
</section>

<section id="approach" class="approach">
  <div class="wrap three">
    <div><h3>Self-hosted</h3><p>The studio's applications run on infrastructure it operates, with health checks, verified backups and one-step rollback.</p></div>
    <div><h3>Private by design</h3><p>No trackers or advertising on this website. The studio's products collect what they need and nothing more.</p></div>
    <div><h3>Tested before release</h3><p>Every change passes automated checks before it ships, and releases are checked live after deployment.</p></div>
  </div>
</section>
{contact_section()}
"""
    return page("/", NAME, DESC, body)


def founder():
    focus = "".join(f"<li>{e(x)}</li>" for x in F["focus"])
    work = "".join(f'<li><a href="{u("/projects/" + p["slug"] + "/")}">{e(p["name"])}</a>: {e(p["summary"])}</li>' for p in PROJECTS)
    body = f"""
<section class="case-hero founder-hero">
  <div class="wrap fh-grid">
    <div>
      <p class="crumbs"><a href="{u('/')}">Studio</a> <span aria-hidden="true">/</span> Founder</p>
      <p class="eyebrow">Meet the founder</p>
      <h1>{e(F['name'])}</h1>
      <p class="lede">{e(F['title'])}, {NAME}</p>
      <ul class="chips">{focus}</ul>
      <div class="actions"><a class="btn gold" href="{F['github']}">{GH} github.com/DaCameraGirl</a></div>
    </div>
    {portrait(big=True)}
  </div>
</section>
<section class="case-body founder-body">
  <div class="wrap case-grid">
    <div class="prose">
      <h2>About</h2>
      <p>{e(F['name'])} is the founder and creator of {NAME}. Her work spans software development, DevOps, agentic AI engineering, game development and interactive digital experiences.</p>
      <p>She leads each project from the first idea through design, engineering, testing and release, and sets the creative direction for how every product looks, sounds and feels.</p>
      <h2>Agentic AI Engineering</h2>
      <p>Her graduate studies are in Agentic AI Engineering: AI systems that plan, act and cooperate. That focus shows in the studio's work, from SantaOps, where eight agents coordinate through shared memory, to the way the studio designs, tests and delivers software.</p>
      <h2>Technical development</h2>
      <p>The studio's public projects:</p>
      <ul class="worklist">{work}</ul>
      <p>Behind them is infrastructure the studio runs itself: its own hosting platform, automated test and release pipelines, monitoring, verified backups and rollback.</p>
      <h2>Creative direction</h2>
      <p>From visual identity and interface design to music, imagery and storytelling, she directs the creative side of every release, so that each product feels considered as well as working well.</p>
    </div>
    <aside class="meta">
      <p class="label">Role</p><p>{e(F['title'])}</p>
      <p class="label">Studio</p><p>{NAME}</p>
      <p class="label">Focus</p><ul>{focus}</ul>
      <p class="label">Code</p><p><a href="{F['github']}">github.com/DaCameraGirl</a></p>
    </aside>
  </div>
</section>
"""
    body += contact_section()
    return page("/founder/", f"{F['name']}, {F['title']}", f"Meet {F['name']}, founder and creator of {NAME}.", body)


def project(p, i):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    feats = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in p["features"])
    paras = "".join(f"<p>{e(x)}</p>" for x in p["body"])
    stack = "".join(f"<li>{e(x)}</li>" for x in p["stack"])
    body = f"""
<section class="case-hero">
  <div class="wrap">
    <p class="crumbs"><a href="{u('/#work')}">Work</a> <span aria-hidden="true">/</span> {e(p["name"])}</p>
    <p class="eyebrow">{e(CAT[p["category"]]["title"])}</p>
    <h1>{e(p["name"])}</h1>
    <p class="lede">{e(p["tagline"])}</p>
    <div class="actions">{f'<a class="btn gold" href="{p["url"]}">{e(p["cta"])}</a>' if p.get("url") else ''}<span class="status">{e(stage(p))}</span>{'<span class="status preview">Private preview</span>' if p.get("preview") else ''}</div>
  </div>
  <div class="wrap">{shot(p, cls="case-shot", eager=True, sizes="(min-width: 1230px) 1180px, 94vw")}</div>
</section>
<section class="case-body">
  <div class="wrap case-grid">
    <div class="prose"><h2>Overview</h2>{paras}</div>
    <aside class="meta"><p class="label">Type</p><p>{e(p["kind"])}</p><p class="label">Built with</p><ul>{stack}</ul>
      <p class="label">Release stage</p><p>{e(stage(p))}{('<br><span class="note">' + e(p["status_note"]) + '</span>') if p.get("status_note") else ''}</p>
      {f'<p class="label">Visit</p><p><a href="{p["url"]}">{e(p["url"].split("//")[1].rstrip("/")).replace(".", ".<wbr>")}</a></p>' if p.get("url") else ''}
      <p class="label">Created by</p><p><a href="{u('/founder/')}">{e(F['name'])}</a></p></aside>
  </div>
  <div class="wrap"><h2 class="feat-title">Highlights</h2><ul class="feats">{feats}</ul></div>
  <div class="wrap next"><a href="{u('/projects/' + nxt['slug'] + '/')}"><span class="label">Next project</span><span class="next-name">{e(nxt['name'])} <span aria-hidden="true">&rarr;</span></span></a></div>
</section>
"""
    return page(f"/projects/{p['slug']}/", p["name"], f"{p['name']}: {p['summary']}", body)


def legal(path, title, sections):
    inner = "".join(f"<h2>{e(h)}</h2>" + "".join(f"<p>{x}</p>" for x in ps) for h, ps in sections)
    body = f"""
<section class="case-hero legal-hero"><div class="wrap narrow"><p class="eyebrow">{NAME}</p><h1>{e(title)}</h1>
<p class="lede">Last updated {UPDATED}</p></div></section>
<section class="case-body legal"><div class="wrap narrow prose">{inner}</div></section>"""
    return page(path, title, f"{title} for the {NAME} website.", body)


def privacy():
    gh = f'<a href="{F["github"]}">github.com/DaCameraGirl</a>'
    return legal("/privacy/", "Privacy", [
        ("Who runs this website", [f"This website, dacameragirlstudios.com, is operated by {e(F['name'])}, who publishes her work under the studio name {NAME}."]),
        ("What this website does not do", ["It has no accounts, sign-in, forms, comments or purchases. It sets no cookies, uses no analytics, advertising or tracking tools, and loads no fonts, scripts or images from other companies. Nothing you do here is used to build a profile of you."]),
        ("Technical information", ["Like every website, pages travel over the internet. Requests pass through Cloudflare, which provides the secure connection and protection against abuse, and reach the studio's own server. These systems can process technical details such as your IP address, browser type and the page requested, for security and reliability. That information is not sold or shared for marketing."]),
        ("Links to the studio's products", ["Project pages link to the studio's applications and to GitHub. Those sites have their own privacy policies, which apply when you visit them."]),
        ("Children", ["This website does not knowingly collect personal information from anyone, including children."]),
        ("Changes and questions", [f"If this policy changes, the new version will be posted here with a new date. Questions can be raised through the studio's GitHub profile, {gh}."]),
    ])


def terms():
    return legal("/terms/", "Terms", [
        ("About these terms", [f"These terms apply to dacameragirlstudios.com, operated by {e(F['name'])} under the studio name {NAME}. By using the website you accept them."]),
        ("Content", [f"The text, screenshots, designs and branding on this website are &copy; {YEAR} {e(F['name'])}, all rights reserved, unless stated otherwise. You may link to any page. Please do not copy or reuse the content or branding without permission."]),
        ("Project names", [f"{NAME}, the studio's camera mark and the project names shown here identify the studio's work and may not be used in a way that suggests endorsement or affiliation."]),
        ("The studio's products", ["Each application has its own terms and policies, which apply when you use it. Descriptions here are summaries; the product itself is the authority on what it does. Products marked as in development may change."]),
        ("No warranty", ["The website is provided as it is, for information. Reasonable care goes into keeping it accurate and available, but no guarantee is given that it is complete, current or uninterrupted."]),
        ("Changes", ["These terms may be updated. The date at the top shows when they last changed."]),
    ])


def not_found():
    body = f"""
<section class="case-hero nf"><div class="wrap narrow"><p class="eyebrow">404</p><h1>This page is not here.</h1>
<p class="lede">The address may have changed. The studio's work is one click away.</p>
<div class="actions"><a class="btn gold" href="{u('/')}">Back to the studio</a></div></div></section>"""
    return page("/404.html", "Page not found", "This page could not be found.", body)


def build(out):
    def write(rel, text):
        full = os.path.join(out, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    def at(path, fn, *args):
        global CUR
        CUR = path  # the body is rendered before page() runs, so set the page's path first
        return fn(*args)
    write("index.html", at("/", home))
    write("founder/index.html", at("/founder/", founder))
    write("privacy/index.html", at("/privacy/", privacy))
    write("terms/index.html", at("/terms/", terms))
    for i, p in enumerate(PROJECTS):
        write(f"projects/{p['slug']}/index.html", at(f"/projects/{p['slug']}/", project, p, i))
    write("404.html", at("/404.html", not_found))
    urls = ["/", "/founder/"] + [f"/projects/{p['slug']}/" for p in PROJECTS] + ["/privacy/", "/terms/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{x}</loc></url>\n" for x in urls) + "</urlset>\n")
    return len(urls)


if __name__ == "__main__":
    if len(sys.argv) in (3, 4) and sys.argv[1] == "--preview":
        # python tools/build.py --preview DIR [EXTRA.json]: EXTRA holds private preview projects kept outside
        # this public repository; their images sit in an img/ folder beside it.
        PREVIEW = True
        out = os.path.abspath(sys.argv[2])
        if os.path.exists(out):
            shutil.rmtree(out)
        shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(out, "assets"))
        if len(sys.argv) == 4:
            EXTRA = True
            extra = json.load(open(sys.argv[3], encoding="utf-8"))["projects"]
            for x in extra:
                x["preview"] = True
            PROJECTS.extend(extra)
            img = os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])), "img")
            for f in os.listdir(img) if os.path.isdir(img) else []:
                shutil.copy(os.path.join(img, f), os.path.join(out, "assets", "img", f))
        shutil.copy(os.path.join(ROOT, "favicon.svg"), out)
        print("preview:", build(out), "pages in", out)
    else:
        print("built", build(ROOT), "pages")
