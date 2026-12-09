"""Check the static site: every local file a page links to exists, every
#anchor points at an element id on the page, and the JSON/XML files parse.

Usage: python .github/scripts/check_site.py [site_root]
"""
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

PAGES = ["index.html", "404.html"]
BASE = "/my-portfolio/"  # GitHub Pages project-site prefix (used by 404.html)
SKIP_SCHEMES = {"http", "https", "mailto", "tel", "data", "javascript"}


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs = set(), []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
            if name in ("href", "src") and value:
                self.refs.append((tag, value.strip()))
            if name == "srcset" and value:
                for url in srcset_urls(value):
                    self.refs.append((tag, url))


def srcset_urls(value: str) -> list[str]:
    """URLs in a srcset value. A URL can contain commas (data: URLs), so split the way the HTML
    standard does: a URL runs to the next whitespace, and its descriptors run to the next comma."""
    urls, pos, n = [], 0, len(value)
    while pos < n:
        while pos < n and (value[pos].isspace() or value[pos] == ","):
            pos += 1
        start = pos
        while pos < n and not value[pos].isspace():
            pos += 1
        url = value[start:pos]
        if url.endswith(","):
            url = url.rstrip(",")
        else:
            depth = 0
            while pos < n:
                ch = value[pos]
                pos += 1
                if ch == "(":
                    depth += 1
                elif ch == ")" and depth:
                    depth -= 1
                elif ch == "," and not depth:
                    break
        if url:
            urls.append(url)
    return urls


def parse(path: Path) -> Collector:
    parser = Collector()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def check_page(root: Path, page: str, ids: dict) -> list[str]:
    path = root / page
    problems = []
    for tag, ref in parse(path).refs:
        parts = urlsplit(ref)
        if parts.scheme in SKIP_SCHEMES or ref.startswith("//"):
            continue
        if not parts.path:
            target_page = page
        elif parts.path.startswith(BASE) or parts.path == BASE.rstrip("/"):
            target_page = unquote(parts.path[len(BASE):]) or "index.html"
        elif parts.path.startswith("/"):
            problems.append(f"{page}: <{tag}> path outside {BASE}: {ref}")
            continue
        else:
            target_page = unquote(parts.path)
        target = root / target_page
        if target.is_dir():
            target, target_page = target / "index.html", f"{target_page.rstrip('/')}/index.html".lstrip("/")
        if not target.exists():
            problems.append(f"{page}: <{tag}> points to a missing file: {ref}")
        elif parts.fragment and target.suffix == ".html":
            page_ids = ids.get(target_page)
            if page_ids is None:
                page_ids = ids[target_page] = parse(target).ids
            # Browsers percent-decode a fragment before matching it to an id (#caf%C3%A9 -> id="café").
            if parts.fragment not in page_ids and unquote(parts.fragment) not in page_ids:
                problems.append(f"{page}: <{tag}> anchor #{parts.fragment} not found in {target_page}")
    return problems


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    problems, ids = [], {}
    for page in PAGES:
        if (root / page).exists():
            problems += check_page(root, page, ids)
        else:
            problems.append(f"missing page: {page}")
    try:
        manifest = json.loads((root / "site.webmanifest").read_text(encoding="utf-8"))
        for icon in manifest.get("icons", []):
            src = urlsplit(icon["src"]).path
            if src and not src.startswith("/") and not (root / unquote(src)).exists():
                problems.append(f"site.webmanifest: missing icon {icon['src']}")
    except (OSError, ValueError, KeyError) as exc:
        problems.append(f"site.webmanifest: {exc}")
    try:
        ET.parse(root / "sitemap.xml")
    except (OSError, ET.ParseError) as exc:
        problems.append(f"sitemap.xml: {exc}")
    for line in problems:
        print(line)
    print(f"{len(problems)} problem(s) found" if problems else "Site check passed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
