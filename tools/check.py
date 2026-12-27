#!/usr/bin/env python3
"""Checks the site before it can be merged. Standard library only.

- The committed pages match what tools/build.py generates.
- Every page links only to hosts in tools/approved-hosts.txt (the projects approved for publication) and
  loads nothing from another host: no fonts, scripts, analytics or images from third parties.
- Basic accessibility and metadata: one h1, alt text on every image, a title, a description, a canonical link.

The studio's hosting platform repeats the link check on the exact commit before every deploy.
"""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
own = {"dacameragirlstudios.com", "www.dacameragirlstudios.com"}
approved = {l.strip() for l in open("tools/approved-hosts.txt", encoding="utf-8") if l.strip()}
bad = []

before = {f: open(f, "rb").read() for f in glob.glob("**/*.html", recursive=True) + ["sitemap.xml"]}
subprocess.run([sys.executable, "tools/build.py"], check=True, stdout=subprocess.DEVNULL)
after = {f: open(f, "rb").read() for f in glob.glob("**/*.html", recursive=True) + ["sitemap.xml"]}
for f in sorted(set(before) | set(after)):
    if before.get(f) != after.get(f):
        bad.append(f"{f}: out of date; run python tools/build.py and commit the result")

pages = sorted(glob.glob("**/*.html", recursive=True))
for page in pages:
    t = open(page, encoding="utf-8").read()
    for host in re.findall(r'href="https?://([^/"]+)', t):
        if host not in approved:
            bad.append(f"{page}: links to {host}, which is not in tools/approved-hosts.txt")
    loads = re.findall(r'\bsrc(?:set)?="(?:[^"]*\s)?(?:https?:)?//([^/"\s]+)', t)
    loads += re.findall(r'<link\b(?=[^>]*\brel="(?:stylesheet|preload|modulepreload|icon|apple-touch-icon|manifest)")[^>]*\bhref="(?:https?:)?//([^/"]+)', t)
    bad += [f"{page}: loads a resource from {h}" for h in loads if h not in own]
    if len(re.findall(r"<h1\b", t)) != 1: bad.append(f"{page}: needs exactly one h1")
    bad += [f"{page}: image without alt: {i[:60]}" for i in re.findall(r"<img\b[^>]*>", t) if " alt=" not in i]
    for need in ("<title>", 'name="description"', 'rel="canonical"', 'lang="en"', 'name="viewport"'):
        if need not in t: bad.append(f"{page}: missing {need}")
    for ref in re.findall(r'(?:src|href)="(/[^"#?]*)', t):
        path = ref.lstrip("/") or "index.html"
        if path.endswith("/"): path += "index.html"
        if not os.path.exists(path): bad.append(f"{page}: broken internal link {ref}")

print(*bad, sep="\n") if bad else None
print(f"{len(pages)} pages, {len(bad)} problems")
sys.exit(1 if bad or not pages else 0)
