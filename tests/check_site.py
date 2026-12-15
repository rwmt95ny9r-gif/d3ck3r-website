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

# v0.4: crest and claim hero, single email button in contact; legal operator stays named.
for f in (root/'index.html', root/'en/index.html'):
    html=f.read_text()
    assert 'Michael Decker' not in html, f
    assert '<h1 id="hero-title" class="claim">' in html, f
    hero, contact = html.split('<section class="shell contact" id="kontakt"', 1)
    assert 'mailto:' not in hero and 'class="cta"' not in html, f
    assert html.count('mailto:dialog@d3ck3r.de') == 1, f
    assert '<a class="contact-button" href="mailto:dialog@d3ck3r.de">' in contact, f
    assert '>dialog@d3ck3r.de</a>' not in html, f
    assert ('E-Mail schreiben' if f.parent == root else 'Send email') in contact, f
    assert 'class="accent-rule"' not in html and html.count('D<span>3</span>CK<span>3</span>R') == 1, f
for f in (root/'imprint.html', root/'en/imprint.html', root/'privacy.html', root/'en/privacy.html'):
    assert 'Michael Decker' in f.read_text(), f
css=(root/'assets/styles.css').read_text()
favicon=(root/'assets/favicon.svg').read_text()
assert '--accent: #41a4bf' in css and '#41a4bf' in favicon
assert '#65c6dd' not in css and '#65c6dd' not in favicon
assert '.accent-rule' not in css and '.cta' not in css
assert '.contact-button' in css and 'min-height: 44px' in css
print('PASS: minimal bilingual hero, single contact email button, matching accent and legal operator regression checks.')
