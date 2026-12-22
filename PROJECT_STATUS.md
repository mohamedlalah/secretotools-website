# Project status

Last updated: 22 December 2026

## Where things stand

- Maintenance Phases 1 and 2 are committed and pushed on `maintenance/website-audit-dec2026` (based on `main` at `68f2487`).
- Pull request to `main`: https://github.com/mohamedlalah/secretotools-website/pull/2 (open, **not merged**).
- Cloudflare preview, latest commit: https://maintenance-website-audit-de.secretotools-website.pages.dev
- Production still runs `68f2487`. Nothing from this work is live.
- The owner saved the build setting that leaves internal files out (22 December 2026). Verification on a new preview is in progress.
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

1. In Cloudflare, set the build command and output directory from `CLAUDE.md`, then retry the latest preview deployment. Check that `/CLAUDE%2Emd` and `/apps%2Ejson` return 404 on the preview.
2. Review and approve the preview. **No merge into `main` before that.**

## Separate maintenance tasks (other repositories, not started)

- **SecretoBoot README**, repository `mohamedlalah/SecretoBoot-Enterprise`: `README.txt` in the 9.1.0 ZIP says "Run SecretoBoot.exe". The correct file is `SecretoBoot.cmd` in the top folder, as the release notes say; it prepares PowerShell 7 and then starts `app/SecretoBoot.exe`. Correct the README in the next release. Also check whether `entryPoint` in `app/package-metadata.json` should stay `SecretoBoot.exe`.
- **hub.secretotools.com**: it still says store availability is "announced separately", although Secreto Hub is on Google Play.

## Test results on the Cloudflare preview (22 December 2026)

- Passed: all 107 pages and 144 assets are identical to the commit; 214 browser checks (phone and desktop widths, EN, FR and AR) without problems.
- Passed: launcher redirects open the right language in EN, FR and AR; other redirects, the 404 page and security headers work.
- Passed: no existing page, sitemap URL, canonical, title or structured data was lost compared with `main`.
- Lighthouse, 3 pages, mobile: performance, accessibility and best practices 100 (production: 99, 100 and 92). SEO shows 69 only because Cloudflare marks previews `noindex`.
- **Open**: internal files redirect at their normal addresses, but encoded addresses such as `/CLAUDE%2Emd` still show them until the build setting is active.

## Test results (22 December 2026, local)

- Passed: `tools/apps.py check` and `online`: versions, links and SHA-256 values match Google Play and GitHub, and Downloader code 1889088 leads to `/secreto-tv-store/`.
- Passed: 107 pages at 375 px and 1280 px in Chrome (images, overflow, mobile menu, Arabic direction, script errors), served by Cloudflare's Pages emulator with the real `_redirects` and `_headers`.
- Passed: HTML validation of all files with no errors, JSON-LD, internal links, 41 external links, sitemap (104 URLs), `git diff --check`.
- Passed: launcher gallery (open, next, close with Escape).
- Lighthouse in the emulator, 4 runs: 100 in every category. Earlier runs on 7 pages: performance 99 to 100, other categories 100.
- Passed: 15 internal files redirect to `/404` at their normal addresses. Not covered: encoded addresses.
- Passed: privacy translations compared sentence by sentence with the English; two phrases tightened. This is a language check, not legal advice.
- Privacy policies compared with public evidence: both Google Play Data safety sections say no data is collected or shared, and the public source (Shortcuts 1.1.0, Screen Test 1.0.1) has no Internet permission, network code, or advertising, analytics or account library. Not verifiable from public sources: the current Play builds (1.2.0 and 1.0.2), whose source is not published.
- Passed: the build command, on copies of this branch and of `main`. It leaves out exactly the 15 internal files, normal and encoded addresses no longer show them, and all 107 pages still work.
- Not tested: the build setting on Cloudflare itself, installing the apps, real TVs and phones, screen readers.

## Deployment steps

Steps 1 and 2 are done. Step 4 needs the owner's approval.

1. **Commit** on the maintenance branch: done.
2. **Push and pull request**: done. Further pushes update the preview.
3. **Preview**: open the link in the "Cloudflare Pages" check of the pull request, or in the dashboard under Workers & Pages, `secretotools-website`, Deployments. Check there:
   - home, products, downloads, press, timeline and beta in EN, FR and AR, on a phone and a computer;
   - `/CLAUDE.md` and `/apps.json` lead to the 404 page;
   - `/fr/products/secreto-tv-launcher/` opens the launcher page in French;
   - one Google Play, one APK and the SecretoBoot download.
4. **Merge** the pull request into `main`. Cloudflare deploys to production.
5. **Production check**: repeat step 3 on https://secretotools.com and run `python3 tools/apps.py online`.
6. If something is wrong: "Deployment and rollback" in `CLAUDE.md`.
