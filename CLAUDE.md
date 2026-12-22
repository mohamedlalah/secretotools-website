# SecretoTools website

Static multilingual website for https://secretotools.com (owner: Mohamed LALAH). Plain HTML, CSS and JavaScript: no framework, build step, package manager or automated test suite. Hosted on Cloudflare; production branch is `main`.

Read `PROJECT_STATUS.md` first for current state and open questions. Use `RELEASE_CHECKLIST.md` for every app release.

## Structure

**Never edit an HTML page or `sitemap.xml` by hand: they are generated.** Change the source, then run `python3 tools/apps.py build`. The website itself stays static HTML; the generator runs only on the maintainer's computer and needs only Python 3.

- `apps.json`: every fact about the apps (see "App data").
- `tools/site/content/{en,fr,ar}/`: the wording of each page, one file per page and language, with its title, description, canonical and hreflang. A change must be made in the three languages. `{v:app-id}` stands for that app's current version. A version that is a dated fact ("tested with v1.1.0") stays plain text.
- `tools/site/pages/*.py`: layout of each page and the short interface labels (`_("English","Français","العربية")`). `tools/site/core.py`: header, footer, download panel and other shared parts. `tools/site/build.py`: list of pages, and old section addresses to keep.
- `assets/css/site.css` (design system), `home.css`, `inner.css`; `assets/js/site.js`, `home.js`; `assets/fonts/` (self-hosted, open licences); `assets/img/site/` (screens in several sizes). CSS and JavaScript addresses carry a content hash, set by the build.
- `tools/site/brand.py`: the official logo drawings, colours, typefaces and usage rules, shown on the Press Kit page. `tools/press_kit.py` writes the media kit ZIP from it, `apps.json` and the page texts. Older kits (v3.6, v3.7) and the blue logos stay as history: never change or delete them.
- Site icons (`favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `assets/icons/star/`) and the sharing images of each language (`assets/img/share/`) are drawn by `python3 tools/brand_images.py`. Product pages with their own sharing picture are listed in `OWN` in `tools/site/core.py`. App icons are never changed.
- The home page "Latest updates" list is automatic: the three newest `releasedOn` dates and the newest journal article.
- To replace a picture, run the matching helper of `tools/images.sh` with the same name: the layout does not change. Use real screenshots only.
- English at the root, French in `fr/`, Arabic (right to left) in `ar/`.
- `secreto-tv-launcher/` is the first Launcher address. It must stay a real page that opens in Arabic, and `?lang=en|fr|ar` must keep working (videos, QR codes, backlinks). It sends English and French visitors to `/products/secreto-tv-launcher/` and `/fr/products/secreto-tv-launcher/`. Never add a redirect between these addresses in `_redirects`: browsers still remember the former opposite redirect, and the two would loop.
- `secreto-tv-store/index.html` is the script-free page for TV browsers and the Downloader code.
- Root `support.html`, `contact.html`, `privacy.html`, `terms.html` (and `fr/`, `ar/` versions), `download/` and `beta/` are legacy files hidden behind redirects. `styles.css`, `app.js`, the other files of `assets/css/` and the older images are no longer used by the pages, but stay for saved links.
- The Cloudflare build command leaves the internal files out (all of `tools/` included), and `_redirects` sends their normal addresses to the 404 page. They are still public on GitHub: never put confidential information in them, and add each new internal file to both.

## App data

`apps.json` is the single source of truth for names, identifiers, platforms, versions, status, links, SHA-256 values, the Downloader code, localized descriptions, page paths and images.

To release a new version:

1. Edit the app in `apps.json` (`version`, `releasedOn`, `releaseUrl`, `downloadUrl`, `sha256`) and set `verifiedOn`. `releasedOn` is the GitHub publication date, or "Updated on" in Google Play.
2. `python3 tools/apps.py online` compares it with Google Play, GitHub and the Downloader code.
3. `python3 tools/apps.py build` writes every page and `sitemap.xml`.
4. `python3 tools/apps.py check` reports pages that are not up to date and texts that still speak about an older version. Correct the texts in `tools/site/content/`, build again, and repeat until it prints `OK`. If it says the Press Kit ZIP is out of date, run `python3 tools/press_kit.py`.

To publish an app that was "coming soon", also set `status` to `released`, fill in its identifier and links, and review its texts.

## Rules

- Use official sources only (Google Play listing, GitHub Releases). Never guess a package name, version, URL or Downloader code.
- "Available on Google Play" requires a public listing that returns HTTP 200. Internal, closed or in-review builds do not count.
- Do not publish unreleased apps, private APKs, or licensing details.
- Do not add new YouTube, Telegram, social or secretofnet.com links until the owner lifts that decision.
- Keep older GitHub releases. The website recommends the latest verified version only.
- SecretoBoot belongs in the separate Windows / PC Tools section. Credit the original Remouse project wherever Remouse Multilingual is presented.
- Preserve the visual identity (Moroccan Premium: `#071C18` `#103C32` `#F2EFE5` `#C5A46D` `#F8FAFC`, eight-point star, subtle Zellige), official app icons, URLs and historical journal/changelog entries.
- Do not commit, push, merge or deploy without the owner's approval.

## Deployment and rollback

Pushing a branch other than `main` creates a Cloudflare Pages preview. Merging into `main` deploys to production. Previews always answer `X-Robots-Tag: noindex`; the live site must not. The steps, the current production version and the rollback target are in `PROJECT_STATUS.md`.

Rollback after a bad deployment:

1. Cloudflare dashboard: Workers & Pages, `secretotools-website`, Deployments, menu of the last good **production** deployment, "Rollback to this deployment". This restores the site at once; previews cannot be used.
2. Then undo the change in Git through a pull request, or the next deployment brings it back: `git revert -m 1 <merge commit>` for a merge commit, or `git revert <commit>` after a squash merge. Never force-push `main`.

### Build setting that leaves internal files out

Active since 22 December 2026 (also right for the new design: `tools` is already in it), in the Cloudflare dashboard (Workers & Pages, `secretotools-website`, Settings, Build). Check on any deployment: `/CLAUDE%2Emd` must return 404. Cloudflare may serve an old copy for up to one week, so test on the deployment's own address or add `?fresh=1`; to remove one, purge that exact URL (`PROJECT_STATUS.md`). It changes no site file, URL or framework.

Build command:

```text
rm -rf dist && mkdir dist && git archive HEAD | tar -x -C dist && cd dist && rm -rf .github tools .gitignore apps.json BUILD_REPORT.json LOCALIZATION_AUDIT_V5.2.json LOCALIZATION_REPORT.json QA_REPORT_V5.3.json CHANGELOG.md CLAUDE.md PROJECT_STATUS.md README.md RELEASE_CHECKLIST.md RELEASE_CHECKLIST_V5.3.md OG_IMAGE_README.txt
```

Build output directory: `dist`

- The list is explicit on purpose. **Every new internal file must be added to this command and to `_redirects`**; files not listed are public.
- It applies to `main` as well as previews. To undo it, restore the previous two values.
- Keep the `_redirects` rules as a second layer.

### Differences Cloudflare adds to live pages

The live HTML is not byte-identical to the files: Cloudflare hides email addresses in it, adds crawler rules to `robots.txt`, and adds an analytics script that the policy in `_headers` blocks. Previews do not show these.

## Local preview

`python3 -m http.server 8000`, then open http://localhost:8000. This does not apply `_redirects` or `_headers`; `npx wrangler pages dev . --ip 127.0.0.1` does (it writes a `.wrangler/` folder, ignored by Git).
