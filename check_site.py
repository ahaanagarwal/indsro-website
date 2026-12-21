"""Check static output and editorial constraints without third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import re

base = Path(__file__).resolve().parent
dist = base / 'dist'
routes = json.loads((base / 'route-map.json').read_text(encoding='utf-8'))
pages = {p: dist / p.lstrip('/') / 'index.html' for p in [*routes['pages'], *routes['redirects']]}
assert set(dist.rglob('*.html')) == set(pages.values()), 'Stale or missing pages'
assert not any((dist/name).exists() for name in ['contact','partner-with-us','enquiry','inquiry'])
forbidden = re.compile(r'contact|enquir|inquir|brochure|mailto:|tel:|whatsapp|wa\.me/|[\w.]+@[\w.-]+\.[a-z]+|discuss a project|partner with us|apply now|\+91\s?[0-9]', re.I)

class Page(HTMLParser):
    def __init__(self, route):
        super().__init__()
        self.route, self.ids, self.links, self.headings = route, set(), [], 0
    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        assert tag not in {'form','textarea','select','input','iframe'}, (self.route,tag)
        if tag == 'h1':
            self.headings += 1
        if tag == 'img':
            assert 'alt' in fields
        if 'id' in fields:
            assert fields['id'] not in self.ids, (self.route, fields['id'])
            self.ids.add(fields['id'])
        for name in ['src','href']:
            if name in fields:
                self.links.append(fields[name])

docs = {}
external = set()
for route, path in pages.items():
    source = path.read_text(encoding='utf-8')
    assert not forbidden.search(source), route
    doc = docs[route] = Page(route)
    doc.feed(source)
    doc.close()
    assert doc.headings == int(route in routes['pages']), route
    if route in routes['redirects']:
        assert '0;url='+routes['redirects'][route]+'"' in source

for route, doc in docs.items():
    for value in doc.links:
        u = urlsplit(value)
        if u.scheme or u.netloc:
            assert value.startswith('https://doi.org/10.'), value
            external.add(value)
            continue
        path = unquote(u.path) or route
        if path.startswith('/assets/'):
            assert (dist / path[1:]).is_file(),value
        else:
            assert path in docs,(route,value)
            if u.fragment:
                assert u.fragment in docs[path].ids,(route,value)
assert len(external)==6
for f in ['site.js','site.css']:
    assert not forbidden.search((dist/'assets'/f).read_text(encoding='utf-8'))
print('Verified',len(docs),'HTML files,',sum(len(d.links) for d in docs.values()),'link and asset references and',len(external),'unique DOI links. No contact features found.')
