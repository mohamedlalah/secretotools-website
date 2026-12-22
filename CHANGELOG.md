# SecretoTools Website Changelog

## Website maintenance — December 2026 audit

- Downloads Center (EN/FR/AR): lists all ten public products, with separate Google Play, GitHub APK and Windows / PC Tools sections and verified versions.
- Secreto Hub, Secreto TV Shortcuts and Secreto TV Screen Test are shown as available on Google Play everywhere, with official links.
- Corrected outdated versions for Secreto TV Manager (1.1.0), Secreto TV Launcher (1.3.3) and Secreto TV Screen Test (1.0.2).
- Timeline, Developer Center and Press Kit statuses updated. Secreto Prayer Clock remains "coming soon".
- Restored the full navigation, mobile menu and footer on the compact Cleaner, Shortcuts and Screen Test pages, and fixed a broken logo link.
- Added missing canonical, hreflang, Open Graph and sitemap entries; replaced a Google Play developer link that returned 404.
- The launcher page accepts `?lang=en|fr|ar`, so visitors keep their language.
- The beta portal separates testing programs from released applications; unverified tester figures and old version plans were removed.
- Replaced heavy images with optimized local WebP versions.
- Added Remouse Multilingual 3.0 and SecretoBoot 9.1.0 (Windows).
- Added `apps.json` as the single source of app data, with `tools/apps.py` to build and check the pages.
- Added French and Arabic versions of the Shortcuts and Screen Test privacy pages and the Screen Test support page.
- Press Kit now covers every released product, with a new asset package (v3.7).
- Removed the unreleased version number from the Secreto Prayer Clock pages.
- Internal repository files redirect to the 404 page.
- Labelled groups such as the language switcher are now announced by screen readers; all HTML files pass validation.
- Added `CLAUDE.md`, `PROJECT_STATUS.md` and `RELEASE_CHECKLIST.md`.

## Secreto TV Store 1.0.0 pages

- Added the Secreto TV Store product page in English, French and Arabic (`/products/secreto-tv-store/`), with the official GitHub release APK, installation steps, APK verification, real 1.0.0 screenshots and GPL-3.0 attribution to OpenShelf.
- Added the language-neutral download page `/secreto-tv-store/` for TV browsers such as Downloader (no script, one large download button, language choice).
- Added the product first on the homepage and in the product catalog (with JSON-LD), and to the sitemap. New assets in `assets/img/tv-store/` and `assets/css/tv-store.css`.
- Added the official Downloader code `1889088` to the product pages (hero and installation steps) in English, French and Arabic.

## Secreto Prayer Clock 1.0.0 pages

- Added the Secreto Prayer Clock product page in English, French and Arabic (`/products/secreto-prayer-clock/`).
- Added its privacy policy (`/privacy/`) and the screensaver guide (`/screensaver/`, target of the QR code in the app), including the Secreto TV Manager method.
- Added the product to the homepage, product catalog (with JSON-LD) and sitemap. New assets in `assets/img/prayer-clock/` and `assets/css/prayer-clock.css`.

## v5.3 — Final QA & Enterprise Polish

- Completed a full 90-page English/French/Arabic release audit.
- Repaired the malformed `/beta/` redirect document.
- Added missing viewport and description metadata to utility and redirect pages.
- Added keyboard skip links and stronger focus-visible states.
- Added reduced-motion support.
- Added image dimensions, asynchronous decoding and selective lazy loading.
- Secured external links opened in new tabs.
- Added final link, asset, locale parity, JSON-LD, accessibility and ZIP-integrity checks.
- Added `QA_REPORT_V5.3.json` and `RELEASE_CHECKLIST_V5.3.md`.


## v5.2 — Complete French & Arabic Localization Audit

- Audited all 90 HTML pages across English, French and Arabic.
- Completed French and Arabic translations for the Developer Center, Press Kit, Downloads Center, Product Timeline, product catalog, homepage, legal pages and Engineering Journal metadata.
- Fully localized the French SecretoTools TV Beta Portal.
- Corrected Arabic and French legacy support, privacy, terms and redirect pages.
- Preserved official product names, platform names, technical standards and version identifiers.
- Fixed localized Beta Portal image paths and redirect documents.
- Validated local assets, internal links, language attributes, Arabic RTL direction and JSON-LD.
- Added LOCALIZATION_AUDIT_V5.2.json with a passing validation result.

# Changelog

## v5.1 — Enterprise Full Content
- Restored the complete v3.8/v4.0 site content and all production pages.
- Repaired stylesheet and script paths for French and Arabic pages.
- Added French and Arabic product detail pages.
- Added French and Arabic Engineering Journal article pages.
- Preserved Developer Center, Press Kit, Downloads Center, Timeline, FAQ, legal pages, screenshots, schemas and media assets.
- Improved same-page language switching and RTL support.
- Performed internal asset and HTML validation.

## v4.0.1 — Complete Localization Fix

- Rebuilt the French and Arabic versions of the most important pages.
- Added localized product detail pages and Engineering Journal articles.
- Translated navigation, footer, metadata, legal, support, FAQ, Press Kit, Downloads and Developer Center content where available.
- Improved Arabic RTL routing and same-page language switching.

# SecretoTools Website v4.0 — Global Release

- Added English, French and Arabic site experiences.
- Added RTL support for Arabic.
- Added global language selector and hreflang metadata.
- Added localized canonical, Open Graph and structured data signals.
- Added multilingual XML sitemap.
- Added accessible 404 pages.
- Strengthened security headers and caching rules.
- Improved keyboard focus and reduced-motion accessibility.
- Completed production-readiness validation.

# SecretoTools Website v3.8 — Engineering Journal

- Added `/journal/` Engineering Journal hub.
- Added six launch articles covering Android TV development, UI engineering, QA, privacy and product strategy.
- Added Blog and BlogPosting structured data, Open Graph metadata and breadcrumbs.
- Added Journal links to navigation, footer and sitemap.
- Added dedicated v3.8 social preview image and responsive article layouts.

# SecretoTools Website v3.7 — Downloads Center

- Added a production-ready `/downloads/` center.
- Added official application cards, version details and verified distribution links.
- Added download categories, documentation links, release channels and version history.
- Added platform support, download security guidance and FAQ.
- Added SoftwareApplication, DownloadAction, Breadcrumb and Open Graph metadata.
- Added a dedicated Downloads social image and updated global navigation, footer, redirects and sitemap.

# SecretoTools Website v3.6 — Press Kit

- Added a production-ready `/press/` media center.
- Added short, standard and extended official company descriptions.
- Added verified company facts, product profiles and founder media profile.
- Added downloadable official logos, screenshots, portrait and Press Assets ZIP.
- Added brand colors, usage guidance, media contact and editorial FAQ.
- Added Press Kit SEO, Open Graph, Organization and Breadcrumb structured data.
- Updated global navigation, footer and sitemap.

# SecretoTools Website v3.5.1 — Developer Center Final

- Replaced the temporary founder initials with the official optimized founder portrait.
- Added a complete founder profile and Behind SecretoTools project snapshot.
- Expanded engineering principles, technology stack, quality assurance, security and forward-looking sections.
- Added Person schema linked to the SecretoTools Organization schema.
- Improved Open Graph metadata, responsive layouts, accessibility and reduced-motion behavior.
- Added the official “Built with passion in Morocco” signature.

# SecretoTools Website v3.4 — Phase 3

- Completed the Product Timeline and Roadmap experience.
- Added current ecosystem status, status definitions and confirmed milestone cards.
- Added a transparent four-stage path from evaluation to release.
- Improved timeline SEO, breadcrumbs, structured data, accessibility and responsive layouts.
- Avoided unconfirmed product names, dates and release promises.

# SecretoTools Website v3.3

- Completed Phase 2 product architecture.
- Added `/products/` catalog.
- Expanded `/products/secretotools-tv/`.
- Added `/products/secreto-hub/`.
- Added product breadcrumbs, structured data, FAQs, compatibility, workflow and related-product sections.
- Updated global navigation, footer and sitemap.

# SecretoTools Website Changelog

## v3.2 — 2026-07-30
- Added official Product Timeline page.
- Added released, active-development and planned product statuses.
- Added timeline structured data and sitemap entry.
- Added timeline links across navigation and footer.


## v3.1 — Product identity and polish
- Replaced the temporary Secreto Hub initials with the official product icon.
- Added a real Latest Updates section based on current SecretoTools milestones.
- Improved product-card hover states, hero presentation and footer trust branding.
- Refined responsive behavior for desktop, tablet and mobile layouts.

## v2.0 — 2026-07-06

- Rebuilt the static website for production deployment.
- Improved UI/UX, mobile navigation and accessibility.
- Added complete SEO metadata, Open Graph, Twitter Cards and canonical URLs.
- Added Schema.org structured data.
- Added robots.txt, sitemap.xml, manifest.webmanifest and icons.
- Added Cloudflare Pages headers and redirects.
- Expanded support, download, FAQ, contact, privacy, terms and changelog pages.
- Optimized assets and removed unnecessary code.
