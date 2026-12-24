"""Checks a built copy of the site. Usage: python3 .github/check_site.py _site

Fails if a page is missing its title, description, canonical link, social image,
or single h1, if structured data does not parse or has a date Google can't
read, if Liquid leaked into the output, or if an expected page, redirect, or sitemap entry is missing.
"""
import json
import re
from datetime import date, datetime
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
BASE = "https://tschirh.art"
errors = []


def error(path, msg):
    errors.append(f"{path}: {msg}")
    print(f"::error title=Site check::{path}: {msg}")


def check_dates(path, node):
    """Google wants a full date and time with a time zone in dateModified and
    dateCreated, and an ISO 8601 date or date and time in datePublished."""
    for key in ("dateModified", "dateCreated"):
        if key in node:
            value = str(node[key])
            try:
                ok = "T" in value and datetime.fromisoformat(value).tzinfo is not None
            except ValueError:
                ok = False
            if not ok:
                error(path, f"{key} is not an ISO 8601 date and time with a time zone: {value}")
    if "datePublished" in node:
        value = str(node["datePublished"])
        try:
            (datetime if "T" in value else date).fromisoformat(value)
        except ValueError:
            error(path, f"datePublished is not an ISO 8601 date: {value}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.in_title = "", False
        self.meta, self.links, self.jsonld = {}, {}, []
        self.h1, self.imgs_without_alt = 0, 0
        self.in_jsonld, self.buf = False, ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta.setdefault(key, a.get("content", ""))
        elif tag == "link" and a.get("rel"):
            self.links.setdefault(a["rel"], a.get("href", ""))
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img" and not a.get("alt"):
            self.imgs_without_alt += 1
        elif tag == "script" and a.get("type") == "application/ld+json":
            self.in_jsonld, self.buf = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_jsonld:
            self.jsonld.append(self.buf)
            self.in_jsonld = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_jsonld:
            self.buf += data


required = [
    "index.html", "bio/index.html", "cv/index.html", "publications/index.html", "404.html",
    "sitemap.xml", "robots.txt", "llms.txt", "favicon.ico", "apple-touch-icon.png",
    "assets/img/og-card.jpg", "assets/img/icon.svg", "assets/fonts/b612-400.woff2",
    "assets/fonts/b612-700.woff2", "images/20250114_zach_0024_web.jpg",
    "files/PrePrintDigitalPhenotyping.pdf",
]
redirects = {
    "about/index.html": "/", "about.html": "/", "sitemap/index.html": "/",
    "resume.html": "/cv/", "resume/index.html": "/cv/", "talks/index.html": "/publications/",
    "publication/2013-12-03-tower-shines-for-supercomputing-win.html": "/publications/",
}
publications = [
    "2024-11-17-portability-of-fortrans-do-concurrent-on-gpus",
    "2021-03-06-considerations-in-the-deployment-of-machine-learning-algorithms-on-spaceflight-hardware",
    "2020-07-26-evaluation-of-clustering-techniques-for-gps-phenotyping-using-mobile-sensor-data",
    "2015-10-4-exploring-parallel-programming-models-for-heterogeneous-computing-systems",
    "2014-05-02-prophecy-report",
    "2010-05-01-an-iterative-guidance-algorithm-implementation-in-trick-using-jeod",
    "2010-01-10-trick-optimization",
]
required += [f"publication/{slug}.html" for slug in publications]

for rel in required:
    if not (SITE / rel).is_file():
        error(rel, "expected file is missing")

# IndexNow reads the key from a file at the root that is named after it.
keys = [f for f in SITE.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", f.stem)]
if len(keys) != 1 or keys[0].read_text(encoding="utf-8").strip() != keys[0].stem:
    error("IndexNow key", "expected one <key>.txt at the root that holds its own name")

for rel, target in redirects.items():
    f = SITE / rel
    if not f.is_file():
        error(rel, "redirect page is missing")
    elif f"{BASE}{target}" not in f.read_text(encoding="utf-8"):
        error(rel, f"does not redirect to {target}")

pages = 0
for f in sorted(SITE.rglob("*.html")):
    rel = str(f.relative_to(SITE))
    html = f.read_text(encoding="utf-8")
    if 'http-equiv="refresh"' in html:
        continue
    pages += 1
    if "{{" in html or "{%" in html:
        error(rel, "Liquid tags leaked into the output")
    p = Page()
    p.feed(html)
    if not p.title.strip():
        error(rel, "no <title>")
    if not p.meta.get("description"):
        error(rel, "no meta description")
    if rel != "404.html" and not p.links.get("canonical", "").startswith(BASE):
        error(rel, "canonical link missing or not on tschirh.art")
    if not p.meta.get("og:image", "").startswith(BASE):
        error(rel, "og:image missing")
    if p.h1 != 1:
        error(rel, f"expected one h1, found {p.h1}")
    if p.imgs_without_alt:
        error(rel, f"{p.imgs_without_alt} image(s) without alt text")
    if not p.jsonld:
        error(rel, "no structured data")
    for block in p.jsonld:
        try:
            data = json.loads(block)
        except json.JSONDecodeError as e:
            error(rel, f"structured data does not parse: {e}")
            continue
        types = [node.get("@type") for node in data.get("@graph", [])]
        for node in data.get("@graph", []):
            check_dates(rel, node)
        if "Person" not in types or "WebSite" not in types:
            error(rel, f"structured data lacks Person or WebSite: {types}")
    if rel.startswith("publication/") and "citation_title" not in p.meta and "Report" not in html:
        error(rel, "paper page has no Google Scholar citation tags")

checks = {
    "index.html": ["Zachary", "Tschirhart, PE", "Zach Tschirhart", "/bio/", "Portability of Fortran", "Exploring Parallel Programming Models", "Read the full CV"],
    "bio/index.html": ["About Zach Tschirhart", "Zachary Tschirhart, PE", "ProfilePage", "Speaker bio", "orcid.org/0000-0002-2968-6531"],
    "llms.txt": ["# Zachary Tschirhart, PE", "Zach Tschirhart", "https://tschirh.art/bio/"],
    "cv/index.html": ["Sustainment Technologies, Inc.", "Hewlett Packard Enterprise", "First jobs", "Professional service"],
    "publications/index.html": ["PROPHECY", "Trick Optimization", "Tower Shines for Supercomputing Win", "Generative AI to Accelerate"],
}
for rel, needles in checks.items():
    f = SITE / rel
    if f.is_file():
        text = f.read_text(encoding="utf-8")
        for n in needles:
            if n not in text:
                error(rel, f"expected text not found: {n}")
        if "{{" in text or "{%" in text:
            error(rel, "Liquid tags leaked into the output")

try:
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [e.text for e in ET.parse(SITE / "sitemap.xml").getroot().findall("s:url/s:loc", ns)]
    for want in [f"{BASE}/", f"{BASE}/bio/", f"{BASE}/cv/", f"{BASE}/publications/", f"{BASE}/publication/{publications[0]}"]:
        if want not in locs:
            error("sitemap.xml", f"missing {want}")
    if any("404" in (u or "") for u in locs):
        error("sitemap.xml", "lists the 404 page")
except (ET.ParseError, FileNotFoundError) as e:
    error("sitemap.xml", f"unreadable: {e}")

home = SITE / "index.html"
size = home.stat().st_size if home.is_file() else 0
print(f"::notice title=Site check::{pages} pages checked, {len(errors)} problems, home page HTML {size} bytes")
sys.exit(1 if errors else 0)
