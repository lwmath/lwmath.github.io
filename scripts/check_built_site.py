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
RETIRED_DEMO_ROUTES = (
    "/portfolio/portfolio-1",
    "/portfolio/portfolio-2",
    "/posts/2012/08/blog-post-1",
    "/posts/2012/08/blog-post-4",
    "/posts/2013/08/blog-post-2",
    "/posts/2014/08/blog-post-3",
    "/publication/2009-10-01-paper-title-number-1",
    "/publication/2010-10-01-paper-title-number-2",
    "/publication/2015-10-01-paper-title-number-3",
    "/publication/2024-02-17-paper-title-number-4",
    "/talks/2012-03-01-talk-1",
    "/talks/2013-03-01-tutorial-1",
    "/talks/2014-02-01-talk-2",
    "/talks/2014-03-01-talk-3",
    "/teaching/2014-spring-teaching-1",
    "/teaching/2015-spring-teaching-1",
)
ATOM = "{http://www.w3.org/2005/Atom}"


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
    indexed = [urlsplit(element.text).path for element in sitemap.iter() if element.tag.endswith("}loc")]
    indexed_paths = {path.rstrip("/") for path in indexed}
    if len(indexed) != len(indexed_paths):
        problems.append("The XML sitemap lists duplicate page paths")

    feed = ET.parse(site / "feed.xml")
    feed_paths = [
        urlsplit(link.attrib["href"]).path.rstrip("/")
        for entry in feed.findall(f"{ATOM}entry")
        for link in entry.findall(f"{ATOM}link")
        if link.get("rel", "alternate") == "alternate"
    ]
    if len(feed_paths) != len(set(feed_paths)):
        problems.append("The RSS feed lists duplicate post paths")

    for route in RETIRED_DEMO_ROUTES:
        local = site / route.lstrip("/")
        if (
            local.is_file()
            or local.with_suffix(".html").is_file()
            or (local / "index.html").is_file()
            or route in feed_paths
            or route in indexed_paths
        ):
            problems.append(f"Retired template example {route} is still published")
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
    print(
        f"Checked {len(MAIN_PAGES)} main pages, {len(checked_files)} resource files, "
        f"{len(REDIRECTS)} redirects, the feed, and retired examples."
    )


if __name__ == "__main__":
    try:
        audit(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("_site"))
    except (OSError, ValueError, ET.ParseError) as error:
        sys.exit(str(error))
