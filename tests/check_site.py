from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs=[]; self.ids=set(); self.lang=None
    def handle_starttag(self, tag, attrib):
        a=dict(attrib)
        if tag=='html': self.lang=a.get('lang')
        if a.get('id'): self.ids.add(a['id'])
        for key in ('href','src'):
            if a.get(key): self.refs.append(a[key])
pages={}
for f in root.rglob('*.html'):
    page=Page(); page.feed(f.read_text()); pages[f.resolve()]=page
    assert page.lang in ('de','en'), f
    assert 'main' in page.ids, f
assert len(pages)==7
count=0
for f,page in pages.items():
    for ref in page.refs:
        u=urlsplit(ref)
        if u.scheme=='mailto': assert ref=='mailto:dialog@d3ck3r.de', (f,ref); continue
        if u.scheme or u.netloc: continue
        target=(f.parent/unquote(u.path)).resolve() if u.path else f
        assert target.is_file(), (f,ref)
        if u.fragment: assert u.fragment in pages[target].ids, (f,ref)
        count+=1
assert (root/'assets/images/d3ck3r-crest.webp').stat().st_size==313486
assert 'workflow_dispatch' in (root/'.github/workflows/pages.yml').read_text()
print(f'PASS: {len(pages)} HTML pages, {count} local references and crest size.')
