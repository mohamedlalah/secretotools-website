# App release checklist

Use one copy per release. Tick a line only after checking it yourself.

App: ________ Version: ________ Date: ________

## 1. Stable release
- [ ] Final build is signed, installed and tested on a real device
- [ ] Version name and version code are final
- [ ] No test build, private APK or licensing detail is included

## 2. Google Play (if applicable)
- [ ] Status is **Production**, not internal testing, closed testing or in review
- [ ] `https://play.google.com/store/apps/details?id=<package>` opens in a private window
- [ ] The listing shows the expected version

## 3. GitHub release (if applicable)
- [ ] Release is published, not a draft or pre-release
- [ ] APK downloads, and its SHA-256 matches the published value

## 4. Website content (EN, FR and AR)
- [ ] `apps.json` updated, then `python3 tools/apps.py online`, `build` and `check` all succeed (details in `CLAUDE.md`)
- [ ] App page: version, status, download button, screenshots; its texts are in `tools/site/content/`
- [ ] Wording of the home and `products/` pages still true; a new app also needs a page in `tools/site/`
- [ ] Generated pages look right: `downloads/`, `timeline/`, `press/`, `developer/` counts, `beta`
- [ ] `releasedOn` set, and the home page "Latest updates" list shows the release
- [ ] `python3 tools/press_kit.py` run, so the media kit has the new facts, icon and screenshots
- [ ] `secreto-tv-launcher/` or `secreto-tv-store/` page, if it is that app
- [ ] Search the repository for the previous version number
- [ ] French and Arabic say the same as English, and Arabic displays right to left

## 5. SEO
- [ ] Title, description, canonical, hreflang and Open Graph on new pages
- [ ] New pages appear in `sitemap.xml` (written by the build)
- [ ] New or changed URLs, and new internal files, covered in `_redirects`

## 6. Checks before deployment
- [ ] Every download button and QR code opens the right destination
- [ ] Downloader code still leads to the current APK page
- [ ] Mobile and desktop layouts, and the mobile menu
- [ ] `git diff --check`, and no `.DS_Store` or private data
- [ ] `CHANGELOG.md` and `PROJECT_STATUS.md` updated
- [ ] Owner approves commit, push and deployment

## 7. After deployment
- [ ] Live pages checked in EN, FR and AR
- [ ] Live download links and redirects checked

## 8. Announcements (done by the owner)
- [ ] YouTube video
- [ ] YouTube Shorts and social media
- [ ] LinkedIn post
- [ ] Every description uses the live link and the correct version
