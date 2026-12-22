# SecretoTools website

Static multilingual website for https://secretotools.com (owner: Mohamed LALAH). Plain HTML, CSS and JavaScript: no framework, build step, package manager or automated test suite. Hosted on Cloudflare; production branch is `main`.

Read `PROJECT_STATUS.md` first for current state and open questions. Use `RELEASE_CHECKLIST.md` for every app release.

## Structure

- English at the root, French in `fr/`, Arabic (RTL) in `ar/`. Every page is hand-written per language: a change to app information must be made in all three.
- `styles.css` and `app.js` serve the main site. `assets/css/*.css` holds product-specific styles.
- `secreto-tv-launcher/index.html` is a self-contained trilingual page (JavaScript switcher, `?lang=en|fr|ar`, Arabic by default). `_redirects` sends `/products/secreto-tv-launcher/` there, so the three files under `*/products/secreto-tv-launcher/` are not reachable in production.
- `secreto-tv-store/index.html` is the script-free page for TV browsers and the Downloader code.
- Root `support.html`, `contact.html`, `privacy.html`, `terms.html` (and their `fr/`, `ar/` versions) are legacy files hidden behind redirects.
- The Cloudflare build command leaves the internal files out, and `_redirects` sends their normal addresses to the 404 page. They are still public on GitHub: never put confidential information in them, and add each new internal file to both.

## App data

`apps.json` is the single source of truth for names, identifiers, platforms, versions, status, links, SHA-256 values, the Downloader code, localized descriptions, page paths and images. `tools/apps.py` (Python 3, standard library only) connects it to the pages. The pages stay static HTML.

- **Written by `build`**: everything between `<!-- apps:… -->` and `<!-- /apps:… -->` (downloads cards, press products, timeline and beta release lists), the app JSON-LD of `downloads/` and `timeline/`, released/coming-soon counts, and versions and APK links in home and product cards. Never edit these by hand.
- **Written by hand, compared by `check`**: each app's own page, its JSON-LD, `secreto-tv-launcher/`, `secreto-tv-store/`, and all other wording. Journal and changelog history is not checked.

To release a new version:

1. Edit the app in `apps.json` (`version`, `releaseUrl`, `downloadUrl`, `sha256`) and set `verifiedOn`.
2. `python3 tools/apps.py online` compares it with Google Play, GitHub and the Downloader code.
3. `python3 tools/apps.py build`
4. `python3 tools/apps.py check` lists the hand-written pages still to change, in EN, FR and AR. Repeat until it prints `OK`.

To publish an app that was "coming soon", also set `status` to `released` and fill in its identifier and links.

## Rules

- Use official sources only (Google Play listing, GitHub Releases). Never guess a package name, version, URL or Downloader code.
- "Available on Google Play" requires a public listing that returns HTTP 200. Internal, closed or in-review builds do not count.
- Do not publish unreleased apps, private APKs, or licensing details.
- Do not add new YouTube, Telegram, social or secretofnet.com links until the owner lifts that decision.
- Keep older GitHub releases. The website recommends the latest verified version only.
- SecretoBoot belongs in the separate Windows / PC Tools section. Credit the original Remouse project wherever Remouse Multilingual is presented.
- Preserve the visual identity, URLs and historical journal/changelog entries.
- Do not commit, push, merge or deploy without the owner's approval.

## Deployment and rollback

Pushing a branch other than `main` creates a Cloudflare Pages preview. Merging into `main` deploys to production. The steps, the current production version and the rollback target are in `PROJECT_STATUS.md`.

Rollback after a bad deployment:

1. Cloudflare dashboard: Workers & Pages, `secretotools-website`, Deployments, menu of the last good **production** deployment, "Rollback to this deployment". This restores the site at once; previews cannot be used.
2. Then undo the change in Git through a pull request, or the next deployment brings it back: `git revert -m 1 <merge commit>` for a merge commit, or `git revert <commit>` after a squash merge. Never force-push `main`.

### Build setting that leaves internal files out

Active since 22 December 2026, in the Cloudflare dashboard (Workers & Pages, `secretotools-website`, Settings, Build). Check on any deployment: `/CLAUDE%2Emd` must return 404. Cloudflare may serve an old copy for up to one week, so test on the deployment's own address or add `?fresh=1`; to remove one, purge that exact URL (`PROJECT_STATUS.md`). It changes no site file, URL or framework.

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
