# D3CK3R
Family-oriented website · Modern Heritage · v0.5

## Local preview
From the repository root: `python3 -m http.server 8000`, then open http://localhost:8000.
No build step, backend, dependencies or external assets.

- `index.html`, `en/index.html`: German and English landing page
- `kosmos.html`, `en/kosmos.html`: family project overview
- `imprint.html`, `privacy.html`, and equivalents in `en/`: confirmed legal pages
- `assets/`: shared stylesheet, original crest and favicon
- `tests/check_site.py`: run with Python 3 to verify local references
- `BRAND_STANDARD.md`, `VERSION.md`: design and release baseline

## Release checklist — content approved; deployment pending
- [x] Design, original crest, dialog CTA and claim approved.
- [x] Personal non-commercial operator, public address, contact and email provider confirmed; DE/EN legal pages populated.
- [x] Privacy text and stated email retention practice approved by the operator. Provider and international transfer information based on public provider documentation; contract-specific arrangements were not independently inspected.
- [x] Operator confirms dialog@d3ck3r.de forwarding test succeeded.
- [x] Domain registrar confirmed: IONOS; email forwarding to WEB.DE confirmed.
- [ ] Verify domain ownership in GitHub and configure DNS; protect existing email records.
- [x] Preview noindex tags removed from content pages; robots.txt allows crawling and sitemap; canonical and Open Graph point to d3ck3r.de.
- [x] RELEASE_APPROVED.md records content approval; manual production dispatch remains separate.
- [ ] Merge approved PR into main. In Settings → Pages select GitHub Actions. Restrict github-pages environment to main.
- [ ] Actions → Publish D3CK3R Website → Run workflow (main), type RELEASE. Verify success, page content, and navigation.

The Pages workflow deliberately never deploys on a push or pull request. It also refuses to build while review markers or preview-indexing restrictions remain. The public artifact contains only website files, not documentation/tests.

## Domain
Follow GitHub's [domain verification](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages) and [custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) instructions: verify domain ownership, configure d3ck3r.de in Pages before pointing DNS at GitHub, set the appropriate apex and optional www records with your registrar, wait for the DNS check, then enforce HTTPS. No CNAME file is required for Actions publishing. Do not change MX, SPF, DKIM, DMARC, nameservers or existing unrelated DNS records. No DNS or Pages settings have been changed by this PR.

## Legal review references
- [DDG § 5](https://www.gesetze-im-internet.de/ddg/__5.html)
- [Medienstaatsvertrag § 18](https://www.die-medienanstalten.de/fileadmin/user_upload/Rechtsgrundlagen/Gesetze_Staatsvertraege/Medienstaatsvertrag_MStV.pdf)
- [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)
- [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)

Public website only. Never copy private/internal source material, personal records or secrets into this repository.
