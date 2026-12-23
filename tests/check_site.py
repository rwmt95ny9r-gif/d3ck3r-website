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
assert len(pages)==9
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

# v0.8: complete bilingual project grid and verified internal navigation.
for f in (root/'kosmos.html', root/'en/kosmos.html'):
    html=f.read_text()
    assert html.count('class="kosmos-card"') == 3, f
    assert html.count('class="kosmos-card kosmos-pending"') == 4, f
    assert html.count('class="kosmos-arrow"') == 2, f
    assert html.count('class="kosmos-arrow kosmos-arrow-pending"') == 4, f
    assert 'class="kosmos-next"><div class="kosmos-card"' in html, f
    for url in ["https://minds4motion.com/","https://d2ce4i.com/"]:
        assert html.count('href="'+url+'" target="_blank" rel="external noopener noreferrer"') == 1, (f,url)
    for url in ["https://luogodelcuore.com/","https://von0auf100.com/","https://0911events.com/","https://eestor.com/"]:
        assert 'href="'+url+'"' not in html, (f,url)
    assert html.count('target="_blank"') == 2, f
    assert html.count('class="kosmos-sr-only"') == 2, f
    assert html.count('class="kosmos-status"') == 4, f
    assert ('In Entwicklung' if f.parent == root else 'In development') in html, f
    assert 'assets/styles.css?v=0.8' in html, f
    assert '0911events.de' not in html, f
for f in pages:
    assert 'kosmos.html' in f.read_text(), f
assert '.kosmos-next:last-child:nth-child(odd) { grid-column: 1 / -1; }' in css
assert 'cp index.html kosmos.html' in (root/'.github/workflows/pages.yml').read_text()
print('PASS: bilingual Kosmos grid, approved project destinations and all-page navigation.')

# v0.6: approved source claims and equivalent English copy.
de=(root/'kosmos.html').read_text()
en=(root/'en/kosmos.html').read_text()
for html,claims in [(de,["Think. Feel. Create.","Aus Räumen werden Herzensorte.","In wie vielen Sekunden?<br>Egal. Wir nehmen den längeren Weg.","Momente, die verbinden."]),(en,["Think. Feel. Create.","Turning spaces into places close to the heart.","How many seconds?<br>Doesn't matter. We're taking the long way.","Moments that bring us together."])]:
    for claim in claims:
        assert claim in html, claim
    assert "From Inspiration to Impact." in html
assert 'grid-auto-rows: 1fr' in css
print('PASS: bilingual project claims and flexible equal-height grid.')

# v0.7: EESTOR occupies slot six; the final seventh card automatically spans both columns.
for html,claim in [(de,"Eine Idee mit Geschichte."),(en,"An idea with a history.")]:
    assert '<h2>EESTOR</h2>' in html and claim in html
    assert html.index('<h2>0911EVENTS</h2>') < html.index('<h2>EESTOR</h2>') < html.index('class="kosmos-next"')
    grid=html.split('<ul class="kosmos-grid"',1)[1].split('</ul>',1)[0]
    assert grid.count('<li') == 7 and grid.rsplit('<li',1)[1].startswith(' class="kosmos-next">')
print('PASS: EESTOR sixth project, seventh card Next Generation full-width rule.')

# v0.8: inactive cards are noninteractive and visually distinct.
assert '.kosmos-arrow-pending { color: #78858b; }' in css
for html in (de,en):
    pending=html.split('class="kosmos-card kosmos-pending"')[1:]
    for chunk in pending:
        card=chunk.split('</li>',1)[0]
        assert 'href=' not in card and 'tabindex=' not in card and 'onclick=' not in card
print('PASS: two secure new-tab links; four static pending cards and localized status.')

# v0.9: personal and business contact links are confined to the homepage contact area.
for f in (root/'index.html', root/'en/index.html'):
    html=f.read_text()
    contact=html.split('<section class="shell contact" id="kontakt"',1)[1].split('</section>',1)[0]
    assert contact.count('class="social-link"') == 2, f
    for url in ["https://www.linkedin.com/in/m1chaeld3ck3r/","https://www.instagram.com/m1ch1d3ck3r/"]:
        assert contact.count('href="'+url+'" target="_blank" rel="external noopener noreferrer"') == 1, (f,url)
        assert html.count('href="'+url+'"') == 1, (f,url)
    assert '<span>Business</span>' in contact, f
    assert ('<span>Privat</span>' if f.parent == root else '<span>Personal</span>') in contact, f
    assert contact.count('aria-hidden="true" focusable="false"') == 2, f
    assert 'utm_' not in contact and 'bqrl=' not in contact, f
    assert 'assets/styles.css?v=0.9' in html, f
assert '.social-link:hover, .social-link:focus-visible, .social-link:active { color: var(--accent); }' in css
print('PASS: localized social profile links with accessible labels and safe new-tab behaviour.')
