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
        self.classes = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.classes.extend(attrs.get("class", "").split())
        for name in ("href", "src"):
            if attrs.get(name):
                self.links.append(attrs[name])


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
            # The dropdown and the schedule should both list the complete sequence.
            episode_links = [path for path in targets if path in routes]
            if episode_links[:len(routes)] != routes or episode_links[-len(routes):] != routes:
                errors.append("Home page navigation and schedule disagree with _episodes.")
        if source in routes:
            idx = routes.index(source)
            for other in (idx - 1, idx + 1):
                if 0 <= other < len(routes) and targets.count(routes[other]) < 3:
                    errors.append(f"{source} is missing navigation to {routes[other]}")
        if source in routes or source == Path("aio/index.html"):
            count = 1 if source in routes else len(routes)
            for name in ("objectives", "keypoints"):
                if page.classes.count(name) != count:
                    errors.append(f"{source} should have {count} {name} blocks")
    if errors:
        sys.exit("\n".join(errors))
    print(f"Checked {len(pages)} pages, {len(routes)} episodes and their local links.")


if __name__ == "__main__":
    check(Path(sys.argv[1]), sys.argv[2].rstrip("/") if len(sys.argv) > 2 else "")
