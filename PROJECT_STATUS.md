# Project status

Last updated: 22 December 2026

## Where things stand

- Maintenance Phases 1 and 2 are committed and pushed on `maintenance/website-audit-dec2026` (based on `main` at `68f2487`).
- Pull request to `main`: https://github.com/mohamedlalah/secretotools-website/pull/2 (open, **not merged**).
- Cloudflare preview, latest commit: https://maintenance-website-audit-de.secretotools-website.pages.dev
- Production still runs `68f2487`. Nothing from this work is live.
- The build setting that leaves internal files out is **active** and verified on the preview. It also applies to the next production build.
- Readiness: **PASS**, waiting for the owner's final approval to merge.
- What changed in detail: top entry of `CHANGELOG.md`. App data and how to maintain it: `apps.json` and "App data" in `CLAUDE.md`.

## Completed

**Phase 1, audit:** all public apps listed with verified versions and official links in EN, FR and AR; navigation, broken links, SEO tags and sitemap repaired; heavy images optimized; launcher page keeps the visitor's language; maintenance documents added.

**Phase 2, corrections:** `apps.json` and `tools/apps.py`; SecretoBoot under Windows / PC Tools; Remouse Multilingual; rewritten beta portal; Press Kit v3.7; local Cleaner and Screen Test images; French and Arabic privacy and support pages; internal files redirected.

**Final checks:** HTML labels and the launcher gallery image fixed; access rules tested in Cloudflare's emulator; all checks repeated.

## Owner decisions

- **Secreto Prayer Clock**: "coming soon", with no version number, until its production release is officially confirmed.
- **Beta portal**: kept. **Older GitHub releases**: kept.
- **SecretoBoot 9.1.0** and **Remouse Multilingual 3.0**: listed.

## Waiting for the owner

1. Approve the preview and the merge of pull request 2 into `main`. **No merge before that**; merging deploys to production.

## Separate maintenance tasks (other repositories, not started)

- **SecretoBoot README**, repository `mohamedlalah/SecretoBoot-Enterprise`: `README.txt` in the 9.1.0 ZIP says "Run SecretoBoot.exe". The correct file is `SecretoBoot.cmd` in the top folder, as the release notes say; it prepares PowerShell 7 and then starts `app/SecretoBoot.exe`. Correct the README in the next release. Also check whether `entryPoint` in `app/package-metadata.json` should stay `SecretoBoot.exe`.
- **hub.secretotools.com**: it still says store availability is "announced separately", although Secreto Hub is on Google Play.

## Test results on the Cloudflare preview (22 December 2026)

Final run on the first deployment made with the new build setting (commit `e6e0081`).

- Passed: the build. All 107 pages and 144 assets are identical to the commit.
- Passed: all 15 internal files are left out. Normal addresses redirect to the 404 page and encoded ones return 404.
- Passed: 214 browser checks (phone and desktop widths, EN, FR and AR); launcher redirects keep the language; other redirects, the 404 page and security headers work.
- Passed: 41 external links, SHA-256 values of the 6 GitHub downloads, and the Downloader code.
- Passed: no existing page, sitemap URL, canonical, title or structured data was lost compared with `main`.
- Lighthouse, 4 pages, mobile: performance, accessibility and best practices 100. SEO shows 69 only because Cloudflare marks previews `noindex`.
- Note: Cloudflare can keep old copies of files that were opened before for up to one week. After a change like this, test on the deployment's own address (`<id>.secretotools-website.pages.dev`), or add `?fresh=1`.

## Test results (22 December 2026, local)

- Passed: `tools/apps.py check` and `online`: versions, links and SHA-256 values match Google Play and GitHub, and Downloader code 1889088 leads to `/secreto-tv-store/`.
- Passed: 107 pages at 375 px and 1280 px in Chrome (images, overflow, mobile menu, Arabic direction, script errors), served by Cloudflare's Pages emulator with the real `_redirects` and `_headers`.
- Passed: HTML validation of all files with no errors, JSON-LD, internal links, 41 external links, sitemap (104 URLs), `git diff --check`.
- Passed: launcher gallery (open, next, close with Escape).
- Lighthouse in the emulator, 4 runs: 100 in every category. Earlier runs on 7 pages: performance 99 to 100, other categories 100.
- Passed: privacy translations compared sentence by sentence with the English; two phrases tightened. This is a language check, not legal advice.
- Privacy policies compared with public evidence for the current versions. Shortcuts 1.2.0: the public `play-store-v1.2.0` source has only Bluetooth permissions, with no network code or advertising, analytics or account library. Screen Test 1.0.2: Google Play lists no Internet, location, storage or other sensitive permission. Google Play Data safety for both: no data collected or shared. Not verifiable from public sources: the source of Screen Test 1.0.2, and whether the published Shortcuts build matches that branch.
- Passed: the build command, on copies of this branch and of `main`. It leaves out exactly the 15 internal files, normal and encoded addresses no longer show them, and all 107 pages still work.
- Not tested: installing the apps, real TVs and phones, screen readers.

## Deployment steps

Steps 1 and 2 are done. Step 4 needs the owner's approval.

1. **Commit** on the maintenance branch: done.
2. **Push and pull request**: done. Further pushes update the preview.
3. **Preview**: open the link in the "Cloudflare Pages" check of the pull request, or in the dashboard under Workers & Pages, `secretotools-website`, Deployments. Check there:
   - home, products, downloads, press, timeline and beta in EN, FR and AR, on a phone and a computer;
   - `/CLAUDE.md` leads to the 404 page and `/CLAUDE%2Emd` returns 404;
   - `/fr/products/secreto-tv-launcher/` opens the launcher page in French;
   - one Google Play, one APK and the SecretoBoot download.
4. **Merge** the pull request into `main`. Cloudflare deploys to production.
5. **Production check**: repeat step 3 on https://secretotools.com and run `python3 tools/apps.py online`.
6. If something is wrong: "Deployment and rollback" in `CLAUDE.md`.
