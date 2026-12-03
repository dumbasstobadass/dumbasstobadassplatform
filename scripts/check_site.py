"""Check same-origin pages, assets, and HTML anchors on a served library site."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import unquote, urldefrag, urljoin, urlsplit
from urllib.request import Request, urlopen
import re


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.references = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if fields.get("id"):
            self.ids.add(fields["id"])
        for field in ("href", "src", "poster"):
            if fields.get(field):
                self.references.append(fields[field])


def fetch(url):
    request = Request(url, headers={"User-Agent": "DumbassToBadass-QA/1.0"})
    try:
        with urlopen(request, timeout=15) as response:
            content = response.read()
            kind = response.headers.get_content_type()
        if kind == "text/html":
            page = Page()
            page.feed(content.decode("utf-8"))
            return page.ids, page.references, None
        if kind == "text/css":
            urls = re.findall(r'url\(\s*["\']?([^)"\']+)', content.decode("utf-8"))
            return set(), urls, None
        return set(), [], None if content else "empty response"
    except (OSError, ValueError) as error:
        return set(), [], str(error)


def check(base):
    origin = urlsplit(base).netloc
    pending = {base}
    results = {}
    anchors = set()
    with ThreadPoolExecutor(max_workers=8) as pool:
        while pending:
            batch = sorted(pending)
            for url, result in zip(batch, pool.map(fetch, batch)):
                results[url] = result
            pending.clear()
            for url in batch:
                for ref in results[url][1]:
                    target, fragment = urldefrag(urljoin(url, ref))
                    parsed = urlsplit(target)
                    if parsed.scheme not in ("http", "https") or parsed.netloc != origin:
                        continue
                    if fragment:
                        anchors.add((url, target, unquote(fragment)))
                    if target not in results:
                        pending.add(target)

    failures = [f"{url}: {error}" for url, (_, _, error) in results.items() if error]
    for source, target, fragment in sorted(anchors):
        ids, _, error = results[target]
        if not error and fragment not in ids:
            failures.append(f"{source}: missing anchor {target}#{fragment}")
    for failure in failures:
        print(failure)
    print(f"Checked {len(results)} URLs and {len(anchors)} internal anchor references. Failures: {len(failures)}.")
    return bool(failures)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Homepage URL, local or public")
    raise SystemExit(check(parser.parse_args().url))
