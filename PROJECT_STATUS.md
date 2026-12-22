# Project status

Last updated: 22 December 2026

## Current work: new design (checkpoint, 22 December 2026)

- **Website 4.0 is on a Cloudflare preview and passed its checks. It is not merged and not in production. Merging into `main` needs the owner's explicit final approval.**
- Pull request 3: https://github.com/mohamedlalah/secretotools-website/pull/3 (branch `design/website-4.0`, started from `ccd4b6e`). Tested site commit: `2694b06`; later commits on the branch change only the project documents.
- Preview: https://design-website-4-0.secretotools-website.pages.dev
- **116 pages**: 38 page types in English, French and Arabic (114), plus `/secreto-tv-launcher/` and `/secreto-tv-store/`. The live site has 107: the 9 more are SecretoBoot (6) and the Launcher's own language addresses (3). No former page or file is missing. 18 old HTML files stay behind redirects. Sitemap: 112 addresses.
- Pages are generated: read "Structure" and "App data" in `CLAUDE.md` before changing anything.
- Decided by the owner: Moroccan Premium design; Arabic in IBM Plex Sans Arabic with Amiri for large statements; founder sentence in three languages; SecretoBoot starts from `SecretoBoot.cmd` and has its own page; Launcher address per language; Timeline, Developer Center and Press Kit in the footer; existing YouTube, Instagram, sponsor and project links stay, no new ones.
- Added in the last step: automatic "Latest updates" and the mission text on the home page; Press Kit v4.0 with the new logo; release dates in `apps.json`.
- App data checked online on 22 December 2026: ten released apps; six GitHub files downloaded and their SHA-256 values match; Downloader code 1889088; Secreto Prayer Clock is not on Google Play and stays "coming soon".
- Passed on the real preview: 427 public files identical to the commit, and the 18 old pages redirect; 24 internal addresses closed; 415 former public addresses still work; 112 sitemap addresses, canonical, language links, icons and sharing images; 6,060 layout checks from 320 to 1920 px; 132 interactions (menus, TV remote, Downloads search and filters, support form); Launcher language links; WebKit; Lighthouse 100 in every category on 8 runs, and 100 for accessibility, best practices and SEO on 8 more pages.
- Preview only, not an SEO problem: Cloudflare sends `X-Robots-Tag: noindex` on previews. The pages themselves have no `noindex`. Check after publication that the live site does not send it.
- Not tested: the Safari app, Firefox, real phones and TVs, the Downloader app, screen readers, sending a support email, installing the apps, link previews inside social networks.
- Cloudflare build setting: **no change needed**. The exact command was run on a copy: 447 public files, none internal.
- Site icons and sharing images now use the approved star, in three languages.
- Pictures still to supply: matching Store light and dark pair, Manager 1.1.0 captures, SecretoBoot captures, clean Launcher home screens, optional founder portrait.

### Publishing the new design (each step needs the owner's approval)

1. Done: commit, push, pull request 3 and preview checks.
2. Only after the owner's final approval: merge pull request 3 with a merge commit.
3. Cloudflare deploys `main` to production. The deployment live before the merge is `22c26b17` (commit `ccd4b6e`).
4. Repeat the checks on the live site.
5. Rollback: in Cloudflare, "Rollback to this deployment" on production deployment `22c26b17`; then `git revert -m 1 <merge commit>` through a pull request. Launcher addresses stay safe after a rollback: the old redirects lead to pages that exist in both versions.

## Where things stand

- **The December 2026 website maintenance project is completed.** Phases 1 and 2 are live on https://secretotools.com since 22 December 2026.
- Pull request 2 is merged into `main` as `bf2be7d`: https://github.com/mohamedlalah/secretotools-website/pull/2
- Production deployment of that merge: `d211031c`, made with the build setting that leaves internal files out. The later commit that closes the project changes only `CLAUDE.md` and `PROJECT_STATUS.md`, which are not deployed.
- The branch `maintenance/website-audit-dec2026` is kept at `81d8d81`. Do not delete it.
- What changed in detail: top entry of `CHANGELOG.md`. App data and how to maintain it: `apps.json` and "App data" in `CLAUDE.md`.

## Rollback information

- Last production version before this update: commit `68f2487`.
- In Cloudflare, choose the production deployment of `68f2487` and "Rollback to this deployment". It was built with the old setting, so encoded addresses of internal files open again.
- In Git, through a pull request: `git revert -m 1 bf2be7d`. Full steps are in `CLAUDE.md`.

## Completed

**Phase 1, audit:** all public apps listed with verified versions and official links in EN, FR and AR; navigation, broken links, SEO tags and sitemap repaired; heavy images optimized; launcher page keeps the visitor's language; maintenance documents added.

**Phase 2, corrections:** `apps.json` and `tools/apps.py`; SecretoBoot under Windows / PC Tools; Remouse Multilingual; rewritten beta portal; Press Kit v3.7; local Cleaner and Screen Test images; French and Arabic privacy and support pages; internal files redirected.

**Final checks:** HTML labels and the launcher gallery image fixed; access rules tested in Cloudflare's emulator; all checks repeated.

## Owner decisions

- **Secreto Prayer Clock**: "coming soon", with no version number, until its production release is officially confirmed.
- **Beta portal**: kept. **Older GitHub releases**: kept.
- **SecretoBoot 9.1.0** and **Remouse Multilingual 3.0**: listed.

## Follow-up tasks (separate from the completed maintenance)

Both are optional and done by the owner in the Cloudflare dashboard.

1. **Cached `README.md`**: one old copy still appears at times at `/README%2Emd`. It is not in the deployment, holds nothing confidential, and expires within a week. To remove it now: Cloudflare dashboard, `secretotools.com`, Caching, Configuration, Purge Cache, Custom Purge, URL, enter `https://secretotools.com/README%2Emd`, Purge.
2. **Cloudflare Web Analytics**: Cloudflare adds its script (`static.cloudflareinsights.com`) to live pages, and the security policy in `_headers` blocks it. It was already so before this update. It collects nothing, but causes a console error and lowers Lighthouse best practices from 100 to 92. Recommended: turn off the automatic setup in Cloudflare. Allowing the script instead would first need a review of the privacy policy.

## Separate maintenance tasks (other repositories, not started)

- **SecretoBoot README**, repository `mohamedlalah/SecretoBoot-Enterprise`: `README.txt` in the 9.1.0 ZIP says "Run SecretoBoot.exe". The correct file is `SecretoBoot.cmd` in the top folder, as the release notes say; it prepares PowerShell 7 and then starts `app/SecretoBoot.exe`. Correct the README in the next release. Also check whether `entryPoint` in `app/package-metadata.json` should stay `SecretoBoot.exe`.
- **hub.secretotools.com**: it still says store availability is "announced separately", although Secreto Hub is on Google Play.

## Production test results (22 December 2026)

- Passed: all 107 pages match the commit. On 38 of them the only difference is Cloudflare's protection of email addresses. All assets match, except that Cloudflare adds its own crawler rules above ours in `robots.txt`.
- Passed: 214 browser checks (375 and 1280 px, EN, FR and AR), launcher redirects in the three languages, other redirects, 404 page, security headers, and `www` and `http` redirects.
- Passed: 41 external links; the 6 GitHub downloads match the latest releases and their SHA-256 values; Downloader code 1889088.
- Passed: sitemap (104 URLs), canonical on every page, hreflang on 102 pages and reciprocal. The other two, `/secreto-tv-store/` and `/secreto-tv-launcher/`, have no translated address.
- Passed: the 15 internal files are not in the deployment. Normal addresses redirect to the 404 page; encoded ones return 404, except the cached `README.md` above.
- Lighthouse, 5 pages on mobile and the home page on desktop: performance 99 to 100, accessibility 100, SEO 100, best practices 92 (Cloudflare's blocked script only).
- Before the merge, the preview passed the same checks, with best practices at 100.
- Not tested: installing the apps, real TVs and phones, screen readers.

## Privacy verification limits

- Google Play Data safety for Secreto TV Shortcuts and Secreto TV Screen Test says no data collected and no data shared. This matches the published policies. It is the developer's own declaration.
- Shortcuts 1.2.0: the public `play-store-v1.2.0` source has only Bluetooth permissions, and no network code or advertising, analytics or account library. Not verified: that the published build comes from exactly this source.
- Screen Test 1.0.2: Google Play lists no Internet, location or storage permission. Its source is not public, so the code was not inspected.
- No network traffic was measured on a device. This is not legal advice.

## Test results (22 December 2026, local)

- Passed: `tools/apps.py check` and `online`: versions, links and SHA-256 values match Google Play and GitHub, and Downloader code 1889088 leads to `/secreto-tv-store/`.
- Passed: 107 pages at 375 px and 1280 px in Chrome (images, overflow, mobile menu, Arabic direction, script errors), served by Cloudflare's Pages emulator with the real `_redirects` and `_headers`.
- Passed: HTML validation of all files with no errors, JSON-LD, internal links, 41 external links, sitemap (104 URLs), `git diff --check`.
- Passed: launcher gallery (open, next, close with Escape).
- Lighthouse in the emulator, 4 runs: 100 in every category. Earlier runs on 7 pages: performance 99 to 100, other categories 100.
- Passed: privacy translations compared sentence by sentence with the English; two phrases tightened. This is a language check, not legal advice.
- Passed: the build command, on copies of this branch and of `main`. It leaves out exactly the 15 internal files, normal and encoded addresses no longer show them, and all 107 pages still work.
- Not tested: installing the apps, real TVs and phones, screen readers.

## Deployment steps for the next change

1. Work on a new branch from `main`; push it only with the owner's approval. Cloudflare creates a preview.
2. Check the preview: home, products, downloads, press, timeline and beta in EN, FR and AR, on a phone and a computer; `/CLAUDE%2Emd` returns 404; `/fr/products/secreto-tv-launcher/` opens in French; one Google Play, one APK and the SecretoBoot download.
3. Merge into `main` only with the owner's approval. Cloudflare deploys to production.
4. Repeat step 2 on https://secretotools.com and run `python3 tools/apps.py online`.
5. If something is wrong: "Deployment and rollback" in `CLAUDE.md`.
