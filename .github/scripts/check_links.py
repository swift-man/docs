"""Check the documentation hub and README for matching entries and tracked files."""

import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class HubLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_main = False
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main = True
        elif tag == "a" and self.in_main:
            self.links.append((self.getpos()[0], dict(attrs).get("href") or ""))

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False


def readme_links(markdown):
    in_docs = False
    for line_number, line in enumerate(markdown.splitlines(), 1):
        if line.startswith("## "):
            in_docs = line.strip() == "## Documentation"
        elif in_docs:
            for href in re.findall(r"\[[^]]*\]\(([^)]*)\)", line):
                yield line_number, href


def entry_path(href, domain):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        if url.scheme != "https" or url.netloc != domain:
            raise ValueError("expected a local path or HTTPS documentation URL")
    path = unquote(url.path).removeprefix("/")
    if not path or ".." in path.split("/") or "\\" in path:
        raise ValueError("invalid documentation path")
    target = Path(path)
    if not target.parts or target == Path("index.html"):
        raise ValueError("link points to the hub")
    if not target.suffix or path.endswith("/"):
        target /= "index.html"
    return target.as_posix()


def check_links(source, links, tracked, domain):
    errors = []
    targets = {}
    if not links:
        errors.append(f"{source}: no documentation links found")
    for line, href in links:
        try:
            target = entry_path(href, domain)
            targets.setdefault(target, line)
            if target not in tracked:
                raise ValueError(f"missing tracked file {target!r}")
        except ValueError as error:
            errors.append(f"{source}:{line}: {href!r} - {error}")
    return targets, errors


def check_documents(hub_links, readme_links, tracked, domain):
    hub, errors = check_links("index.html", hub_links, tracked, domain)
    readme, readme_errors = check_links("README.md", readme_links, tracked, domain)
    errors.extend(readme_errors)
    for path in sorted(hub.keys() - readme.keys()):
        errors.append(f"README.md: missing {path!r} (listed in index.html:{hub[path]})")
    for path in sorted(readme.keys() - hub.keys()):
        errors.append(f"index.html: missing {path!r} (listed in README.md:{readme[path]})")
    return errors


def main():
    # The index includes all tracked paths even with a sparse checkout.
    files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    tracked = set(files)
    domain = Path("CNAME").read_text().strip()
    hub = HubLinks()
    hub.feed(Path("index.html").read_text())
    hub.close()
    readme = list(readme_links(Path("README.md").read_text()))
    print(f"index.html: {len(hub.links)} documentation links")
    print(f"README.md: {len(readme)} documentation links")
    errors = check_documents(hub.links, readme, tracked, domain)
    for error in errors:
        print(error)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
