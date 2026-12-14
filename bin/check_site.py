"""Check a Jekyll build from the lesson root, with an optional Pages base path."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self._article = False
        self._heading = False
        self._text = []
        self._title = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "article":
            self._article = True
        if tag == "h1":
            self._heading = True
        for name in ("href", "src"):
            if attrs.get(name):
                self.links.append(attrs[name])

    def handle_endtag(self, tag):
        if tag == "article":
            self._article = False
        if tag == "h1":
            self._heading = False

    def handle_data(self, data):
        if self._article:
            self._text.append(data)
        if self._heading:
            self._title.append(data)

    @property
    def text(self):
        return " ".join("".join(self._text).split())

    @property
    def title(self):
        return "".join(self._title).split(": ", 1)[-1].strip()


def check(root, base):
    pages = {path.relative_to(root): Page(path) for path in root.rglob("*.html")}
    errors = []
    episodes = sorted(Path("_episodes").glob("*.md"))
    if not episodes:
        sys.exit("Run this check from the lesson source directory.")
    routes = [Path(src.stem, "index.html") for src in episodes]
    for route in [Path("index.html"), Path("setup.html"), Path("reference.html"),
                  Path("aio/index.html"), *routes]:
        if route not in pages:
            errors.append(f"Missing page {route}")

    for source, page in pages.items():
        targets = []
        for link in page.links:
            parts = urlsplit(urljoin(f"{base}/{source}", link))
            if parts.scheme or parts.netloc:
                continue
            if not parts.path.startswith(base + "/"):
                errors.append(f"{source} links outside {base}/ via {link}")
                continue
            target = Path(unquote(parts.path[len(base) + 1:]))
            if (root / target).is_dir():
                target /= "index.html"
            targets.append(target)
            if not (root / target).is_file():
                errors.append(f"{source} has a broken link to {link}")
            elif parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids:
                errors.append(f"{source} has a missing anchor in {link}")

        if source == Path("index.html"):
            # The dropdown and the contents list should both show every episode.
            episode_links = [path for path in targets if path in routes]
            if episode_links != routes + routes:
                errors.append("Home page navigation and contents disagree with _episodes.")
        if source in routes:
            idx = routes.index(source)
            for other in (idx - 1, idx + 1):
                if 0 <= other < len(routes) and targets.count(routes[other]) < 3:
                    errors.append(f"{source} is missing navigation to {routes[other]}")
        if source in routes and not page.text:
            errors.append(f"Empty episode at {source}")

    # Each episode includes its heading inside the article. Setup and Reference
    # have separate page titles, which the single-page view uses as headings.
    if not errors:
        sections = [pages[Path("index.html")].text]
        for name in ("reference.html", "setup.html"):
            page = pages[Path(name)]
            sections.extend([page.title, page.text])
        sections.extend(pages[path].text for path in routes)
        if pages[Path("aio/index.html")].text != " ".join(sections):
            errors.append("The full exercise differs from the individual lesson pages.")
    if errors:
        sys.exit("\n".join(errors))
    print(f"Checked {len(pages)} pages, {len(routes)} episodes and their local links.")


if __name__ == "__main__":
    check(Path(sys.argv[1]), sys.argv[2].rstrip("/") if len(sys.argv) > 2 else "")
