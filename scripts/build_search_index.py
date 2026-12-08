"""Build the public site search index from the published HTML."""
import argparse
from dataclasses import dataclass, field
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit

VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
SKIP = set('script style svg iframe'.split())
BLOCK = set('article aside br dd div dl dt figcaption h1 h2 h3 h4 li nav ol p section summary ul'.split())

@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)

    def select(self, *tags):
        for child in self.children:
            if isinstance(child, Node):
                if child.tag in tags:
                    yield child
                if child.tag not in SKIP:
                    yield from child.select(*tags)

    def text(self):
        if self.tag in SKIP:
            return ''
        parts = []
        for child in self.children:
            if isinstance(child, Node):
                text = child.text()
                parts.append(f' {text} ' if child.tag in BLOCK else text)
            else:
                parts.append(child)
        return ' '.join(''.join(parts).split())

class Page(HTMLParser):
    # The site serves authored HTML with explicit closing tags.
    def __init__(self):
        super().__init__()
        self.root = Node('root')
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, text):
        self.stack[-1].children.append(text)

def record(node, url, title, kind):
    blocks = [element.text() for element in node.select('p', 'h2', 'h3', 'li', 'summary') if element.text()]
    blocks.extend(image.attrs['alt'] for image in node.select('img') if image.attrs.get('alt'))
    return {'url': url, 'title': title, 'kind': kind, 'blocks': blocks or [node.text()]}

def page_records(path, root):
    doc = Page()
    doc.feed(path.read_text(encoding='utf-8'))
    main = next(doc.root.select('main'), None)
    if not main:
        return
    url = './' + path.relative_to(root).as_posix()
    if path == root / 'index.html':
        yield {'url': './', 'title': 'Dumbass to Badass', 'kind': 'Home', 'blocks': [next(main.select('h1')).text()]}
        for section in (c for c in main.children if isinstance(c, Node) and c.tag == "section"):
            fragment = section.attrs.get('id') or next(
                (n.attrs['id'] for n in section.select('h1', 'h2') if 'id' in n.attrs), ''
            )
            # Video cards are indexed in the browser so refreshed uploads appear immediately.
            if fragment in {'talks', 'socials'}:
                heading = next(section.select('h2'))
                yield {'url': f'./#{fragment}', 'title': heading.text(), 'kind': 'Section',
                       'blocks': ['Talk Library, video, transcripts, notes' if fragment=='talks' else 'YouTube, TikTok, Instagram, latest uploads']}
                continue
            title = next(section.select('h2', 'h1'), None)
            if title:
                yield record(section, f'./#{fragment}' if fragment else './', title.text(), 'Section')
        return

    heading = next(main.select('h1'), None)
    if heading is None:
        return
    title = heading.text()
    is_article = path.parent.name in {'guides', 'posts'}
    article = next(main.select('article'), main) if is_article else main
    entry = record(article, url, title, 'Article' if is_article else 'Page')
    entry['links'] = [
        {'title': link.text(), 'url': link.attrs['href']}
        for link in article.select('a')
        if urlsplit(link.attrs.get('href') or '').scheme in {'http', 'https'} and link.text()
    ]
    yield entry

def build(root):
    entries = [entry for path in sorted(root.rglob('*.html')) for entry in page_records(path, root)]
    output = root / 'search-index.json'
    output.write_text(json.dumps(entries, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    print(f'Indexed {len(entries)} pages and sections.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dist', nargs='?', type=Path, default=Path('dist'))
    build(parser.parse_args().dist)
