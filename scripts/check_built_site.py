#!/usr/bin/env python3
"""Check the academic pages, redirects, and resource links in a Jekyll build."""

import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ORIGIN = "https://lwmath.github.io"
MAIN_PAGES = ("/", "/cv/", "/publications/", "/talks/", "/teaching/", "/notes/", "/others/", "/sitemap/")
REDIRECTS = {"/cv-json/": "/cv/", "/publication/": "/publications/", "/teachings/": "/teaching/"}
DEMO_PAGES = ("/archive-layout-with-content/", "/markdown/", "/portfolio/", "/talkmap.html")
FILE_PREFIXES = ("/files/", "/Teaching/")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.meta = {}

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "a" and attributes.get("href"):
            self.links.append(attributes["href"])
        if tag == "meta":
            key = attributes.get("name") or attributes.get("http-equiv")
            if key:
                self.meta[key.lower()] = attributes.get("content", "")


def read_page(site, route):
    relative = route.lstrip("/")
    if route.endswith("/"):
        relative += "index.html"
    page = Page()
    page.feed((site / relative).read_text(encoding="utf-8"))
    return page


def audit(site):
    problems = []
    checked_files = set()
    for route in MAIN_PAGES:
        page = read_page(site, route)
        for link in page.links:
            target = urlsplit(urljoin(ORIGIN + route, link))
            path = unquote(target.path)
            if target.hostname == urlsplit(ORIGIN).hostname and path.startswith(FILE_PREFIXES):
                checked_files.add(path)
                if not (site / path.lstrip("/")).is_file():
                    problems.append(f"{route} links to missing file {path}")

    for route, expected in REDIRECTS.items():
        page = read_page(site, route)
        _, sep, target = page.meta.get("refresh", "").partition("=")
        actual = urlsplit(target.strip(" \"'")) if sep else None
        if not actual or actual.path != expected or actual.netloc not in ("", urlsplit(ORIGIN).netloc):
            problems.append(f"{route} must redirect to {expected}")

    sitemap = ET.parse(site / "sitemap.xml")
    indexed = {urlsplit(element.text).path for element in sitemap.iter() if element.tag.endswith("}loc")}
    for route in DEMO_PAGES:
        page = read_page(site, route)
        if route in indexed or "noindex" not in page.meta.get("robots", "").split():
            problems.append(f"{route} must be excluded from indexing")
    for route in MAIN_PAGES:
        if route not in indexed:
            problems.append(f"{route} is missing from the sitemap")
    if not checked_files:
        problems.append("The main pages contain no links to the site's resource files")
    if problems:
        raise ValueError("\n".join(problems))
    print(f"Checked {len(MAIN_PAGES)} main pages, {len(checked_files)} resource files, and {len(REDIRECTS)} redirects.")


if __name__ == "__main__":
    try:
        audit(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("_site"))
    except (OSError, ValueError, ET.ParseError) as error:
        sys.exit(str(error))
