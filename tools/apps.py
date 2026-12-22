#!/usr/bin/env python3
"""Keep the website in step with apps.json (Python 3 standard library only).

  python3 tools/apps.py build    write the generated parts of the pages
  python3 tools/apps.py check    compare every page with apps.json (offline)
  python3 tools/apps.py online   compare apps.json with Google Play, GitHub and Downloader

"build" owns the text between <!-- apps:NAME --> and <!-- /apps:NAME -->, the app
entries in some JSON-LD blocks, the released/coming-soon counts, and versions and
download links in the home and product cards. Everything else is written by hand
and only checked.
"""
import html, json, re, sys, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://secretotools.com"
LANGS = ("en", "fr", "ar")
DATA = json.loads((ROOT / "apps.json").read_text("utf-8"))
APPS = DATA["apps"]
RELEASED = [a for a in APPS if a["status"] == "released"]
PENDING = [a for a in APPS if a["status"] != "released"]
SECTIONS = (("play", "google-play"), ("apk", "github-apk"), ("windows", "github-windows"))
# Dated records keep the versions they were written with.
HISTORY = ("journal/", "changelog/")
VERSION = r"\d+\.\d+(?:\.\d+)?"

TEXT = {
    "en": dict(play="Available on Google Play", apk="APK on GitHub", win="Windows download on GitHub", get="Get it on Google Play",
               dl_apk="Download APK", dl_win="Download ZIP", page="Product page", rel="GitHub release →", version="Version",
               platform="Platform", channel="Channel", production="Production", code="Downloader code", category="Category",
               distribution="Distribution", icon="{} icon", signed="signed APK on GitHub Releases", zip="ZIP for Windows on GitHub Releases"),
    "fr": dict(play="Disponible sur Google Play", apk="APK sur GitHub", win="Version Windows sur GitHub", get="Disponible sur Google Play",
               dl_apk="Télécharger l’APK", dl_win="Télécharger le ZIP", page="Page du produit", rel="Version GitHub →", version="Version",
               platform="Plateforme", channel="Canal", production="Production", code="Code Downloader", category="Catégorie",
               distribution="Distribution", icon="Icône {}", signed="APK signé sur GitHub Releases", zip="ZIP pour Windows sur GitHub Releases"),
    "ar": dict(play="متوفر على Google Play", apk="APK على GitHub", win="نسخة Windows على GitHub", get="الحصول عليه من Google Play",
               dl_apk="تنزيل ملف APK", dl_win="تنزيل ملف ZIP", page="صفحة المنتج", rel="الإصدار على GitHub ←", version="الإصدار",
               platform="المنصة", channel="القناة", production="الإنتاج", code="رمز Downloader", category="التصنيف",
               distribution="التوزيع", icon="أيقونة {}", signed="ملف APK موقّع على GitHub Releases", zip="ملف ZIP لنظام Windows على GitHub Releases"),
}
BLANK = 'rel="noopener noreferrer" target="_blank"'
esc = lambda s: html.escape(s, quote=True)


def path(lang, page):
    return ROOT / ("" if lang == "en" else lang) / page


def download_of(app):
    return app["playUrl"] or app["downloadUrl"]


def has_page(app):
    return "#" not in app["pages"]["en"]


def label(app, t):
    return {"google-play": t["play"], "github-apk": t["apk"], "github-windows": t["win"]}[app["channel"]]


def rows(pairs):
    return "<dl>" + "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in pairs) + "</dl>"


def image(app, t, size, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img alt="{esc(t["icon"].format(app["name"]))}" decoding="async" height="{size}" {load} src="{app["icon"]}" width="{size}"/>'


# ---------------------------------------------------------------- generated parts
def download_cards(lang, channel):
    t, out = TEXT[lang], []
    for i, a in enumerate(x for x in RELEASED if x["channel"] == channel):
        play = channel == "google-play"
        facts = [(t["version"], a["version"]), (t["platform"], a["platforms"][lang]), (t["channel"], t["production"] if play else "GitHub Releases")]
        if a["downloaderCode"]:
            facts.append((t["code"], a["downloaderCode"]))
        if play:
            cta = f'<a class="btn primary" href="{a["playUrl"]}" {BLANK}>{t["get"]}</a>'
        else:
            cta = f'<a class="btn primary" href="{a["downloadUrl"]}">{t["dl_win" if channel == "github-windows" else "dl_apk"]}</a>'
        if has_page(a):
            cta += f'<a class="btn" href="{a["pages"][lang]}">{t["page"]}</a>'
        if not play:
            cta += f'<a class="text-link" href="{a["releaseUrl"]}" {BLANK}>{t["rel"]}</a>'
        note = f'<p><small>{esc(a["note"][lang])}</small></p>' if a["note"] else ""
        out.append(f'<article class="download-product{" featured" if i == 0 else ""}" id="app-{a["id"]}">{image(a, t, 128, play and i == 0)}<div>'
                   f'<span class="status-pill live">{label(a, t)}</span><h3>{a["name"]}</h3><p>{esc(a["description"][lang])}</p>{rows(facts)}{note}<div class="cta">{cta}</div></div></article>')
    return "".join(out)


def press_cards(lang):
    t, out = TEXT[lang], []
    for a in RELEASED:
        facts = [(t["version"], a["version"]), (t["category"], a["category"][lang]), (t["platform"], a["platforms"][lang]),
                 (t["distribution"], "Google Play" if a["playUrl"] else "GitHub Releases")]
        note = f'<p><small>{esc(a["note"][lang])}</small></p>' if a["note"] else ""
        out.append(f'<article>{image(a, t, 94)}<div><span class="status-pill live">{label(a, t)}</span><h3>{a["name"]}</h3>'
                   f'<p>{esc(a["description"][lang])}</p>{rows(facts)}{note}<a class="btn" href="{a["pages"][lang]}">{t["page"]}</a></div></article>')
    return "".join(out)


def release_list(lang):
    t = TEXT[lang]
    where = {"google-play": "Google Play", "github-apk": t["signed"], "github-windows": t["zip"]}
    return "".join(f'<li>{a["name"]} {a["version"]} — {where[a["channel"]]}</li>' for a in RELEASED)


def schema(app, lang):
    return {"@type": "SoftwareApplication", "name": app["name"], "applicationCategory": "UtilitiesApplication",
            "operatingSystem": app["operatingSystem"], "softwareVersion": app["version"], "downloadUrl": download_of(app),
            "url": SITE + app["pages"][lang].split("?")[0], "image": SITE + app["icon"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock"},
            "publisher": {"@type": "Organization", "name": "SecretoTools", "url": SITE + "/"}}


def fill(text, name, body, where):
    new, n = re.subn(rf"(<!-- apps:{name} -->).*?(<!-- /apps:{name} -->)", lambda m: m[1] + body + m[2], text, flags=re.S)
    if n != 1:
        raise SystemExit(f"{where}: expected one apps:{name} block, found {n}")
    return new


def edit_jsonld(text, change):
    def one(m):
        data = json.loads(m[2])
        return m[1] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + m[3] if change(data) else m[0]
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', one, text, flags=re.S)


def sync_cards(text):
    """Versions and GitHub links inside home and product cards."""
    def card(m):
        block, name = m[0], re.search(r"<h[23]>([^<]+)</h[23]>", m[0])
        app = next((a for a in RELEASED if name and a["name"] == name[1]), None)
        if not app:
            return block
        block = re.sub(rf"\bv{VERSION}\b", "v" + app["version"], block)
        if app["downloadUrl"]:
            block = re.sub(re.escape(app["repositoryUrl"]) + r'/releases/download/[^"]+', app["downloadUrl"], block)
        return block
    return re.sub(r"<article\b.*?</article>", card, text, flags=re.S)


def generate():
    """Return {file: new text} for every generated page."""
    out = {}
    for lang in LANGS:
        f = path(lang, "downloads/index.html")
        s = f.read_text("utf-8")
        for name, channel in SECTIONS:
            s = fill(s, name, download_cards(lang, channel), f)

        def downloads(d):
            if "@graph" not in d:
                return False
            d["@graph"] = [x for x in d["@graph"] if x.get("@type") != "SoftwareApplication"] + [schema(a, lang) for a in RELEASED]
            return True
        out[f] = edit_jsonld(s, downloads)

        f = path(lang, "timeline/index.html")
        s = fill(f.read_text("utf-8"), "releases", release_list(lang), f)
        s = re.sub(r'(class="roadmap-snapshot">.*?<strong>)\d+(</strong>.*?<strong>)\d+', rf"\g<1>{len(RELEASED)}\g<2>{len(PENDING)}", s, flags=re.S)

        def timeline(d):
            items = d.get("mainEntity", {})
            if items.get("@type") != "ItemList":
                return False
            items["itemListElement"] = [{"@type": "ListItem", "position": i, "item": schema(a, lang)} for i, a in enumerate(RELEASED, 1)]
            return True
        out[f] = edit_jsonld(s, timeline)

        f = path(lang, "developer/index.html")
        out[f] = re.sub(r'(class="behind-grid">.*?<strong>)\d+(</strong>.*?<strong>)\d+', rf"\g<1>{len(RELEASED)}\g<2>{len(PENDING)}", f.read_text("utf-8"), flags=re.S)
        f = path(lang, "press/index.html")
        out[f] = fill(f.read_text("utf-8"), "press", press_cards(lang), f)
        f = path(lang, "beta.html")
        out[f] = fill(f.read_text("utf-8"), "releases", release_list(lang), f)
        for page in ("index.html", "products/index.html"):
            f = path(lang, page)
            out[f] = sync_cards(f.read_text("utf-8"))
    return out


# ------------------------------------------------------------------------- check
def visible(text):
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", text))


def software(node):
    if isinstance(node, dict):
        if node.get("@type") == "SoftwareApplication":
            yield node
        for v in node.values():
            yield from software(v)
    elif isinstance(node, list):
        for v in node:
            yield from software(v)


def check():
    bad = []
    names = {a["name"]: a for a in APPS}
    plays = {a["playUrl"] for a in RELEASED if a["playUrl"]}
    links = {}
    for a in APPS:
        who = a["name"]
        live = a["status"] == "released"
        if live and not (a["version"] and download_of(a)):
            bad.append(f"apps.json: {who} is released but has no version or download link")
        if not live and (a["version"] or download_of(a)):
            bad.append(f"apps.json: {who} is not released, so it must not have a version or download link")
        if a["releaseUrl"] and not (a["releaseUrl"].endswith("/v" + a["version"]) and a["downloadUrl"].startswith(a["releaseUrl"].replace("/tag/", "/download/") + "/")):
            bad.append(f"apps.json: {who} release and download links do not match version {a['version']}")
        if a["downloadUrl"] and not re.fullmatch(r"[0-9a-f]{64}", a["sha256"] or ""):
            bad.append(f"apps.json: {who} needs a SHA-256 value")
        for img in filter(None, (a["icon"], a["image"])):
            if not (ROOT / img[1:]).is_file():
                bad.append(f"apps.json: {who} image is missing: {img}")
        for lang in LANGS:
            if not all(a[k].get(lang) for k in ("description", "platforms", "category", "pages")) or (a["note"] and not a["note"].get(lang)):
                bad.append(f"apps.json: {who} has no {lang} text")
            if not (ROOT / re.split(r"[?#]", a["pages"][lang])[0][1:] / "index.html").is_file():
                bad.append(f"apps.json: {who} page is missing: {a['pages'][lang]}")
        if a["downloadUrl"]:
            links[a["repositoryUrl"]] = a

    for f, text in generate().items():
        if f.read_text("utf-8") != text:
            bad.append(f"{f.relative_to(ROOT)}: out of date, run: python3 tools/apps.py build")

    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(".") or any(h in rel for h in HISTORY):
            continue
        s = f.read_text("utf-8")
        for url in set(re.findall(r'https://github\.com/mohamedlalah/[^"\'\s<>\\]+', s)):
            app = next((a for r, a in links.items() if url.startswith(r + "/")), None)
            tag = re.search(r"/releases/(?:tag|download)/([^/]+)", url)
            if app and tag and tag[1] != "v" + app["version"]:
                bad.append(f"{rel}: old {app['name']} link {url}")
            elif app and re.search(r"\.(apk|zip)$", url) and url != app["downloadUrl"]:
                bad.append(f"{rel}: {app['name']} download is not the one in apps.json: {url}")
            elif not app and re.search(r"\.(apk|zip)$", url):
                bad.append(f"{rel}: download link not listed in apps.json: {url}")
        for url in set(re.findall(r'https://play\.google\.com/store/apps/details\?id=[\w.]+', s)):
            if url not in plays:
                bad.append(f"{rel}: Google Play link not listed in apps.json: {url}")
        for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', s, flags=re.S):
            for item in software(json.loads(block)):
                app = names.get(item.get("name"))
                if not app:
                    bad.append(f"{rel}: JSON-LD app not in apps.json: {item.get('name')}")
                elif item.get("softwareVersion", app["version"]) != app["version"]:
                    bad.append(f"{rel}: JSON-LD shows {app['name']} {item['softwareVersion']}, apps.json has {app['version']}")
                elif item.get("downloadUrl", download_of(app)) != download_of(app):
                    bad.append(f"{rel}: JSON-LD download link differs for {app['name']}")
        for card in re.findall(r"<article\b.*?</article>", s, flags=re.S):
            head = re.search(r"<h[23]>([^<]+)</h[23]>", card)
            app = names.get(head[1]) if head else None
            for v in re.findall(rf"\bv({VERSION})\b", visible(card)) if app else ():
                if v != app["version"]:
                    bad.append(f"{rel}: card shows {app['name']} v{v}, apps.json has {app['version'] or 'no public version'}")
        text = visible(s)
        for a in APPS:
            for v in re.findall(re.escape(a["name"]) + rf" v?({VERSION})\b", text):
                if v != a["version"] and f.parent.name != "downloads":  # downloads keeps a short version history
                    bad.append(f"{rel}: text says {a['name']} {v}, apps.json has {a['version'] or 'no public version'}")
            if has_page(a) and rel in {re.split(r"[?#]", p)[0][1:] + "index.html" for p in a["pages"].values()}:
                if a["version"] and a["version"] not in text:
                    bad.append(f"{rel}: does not mention version {a['version']}")
                if a["downloadUrl"] and a["downloadUrl"] not in s or a["playUrl"] and a["playUrl"] not in s:
                    bad.append(f"{rel}: has no official download link")
                if not a["version"] and re.search(rf"\bv?1\.0\.\d+\b", text):
                    bad.append(f"{rel}: shows a version although {a['name']} is not released")
        code = next(a["downloaderCode"] for a in APPS if a["downloaderCode"])
        if "Downloader" in text:
            bad += [f"{rel}: unknown Downloader code {n}" for n in set(re.findall(r"\b\d{7}\b", text)) if n != code]
    for lang in LANGS:
        for page in ("products", "downloads", "timeline", "press"):
            s = path(lang, page + "/index.html").read_text("utf-8")
            bad += [f"{lang} {page}: {a['name']} is missing" for a in RELEASED if a["name"] not in s]
    return bad


# ------------------------------------------------------------------------ online
def fetch(url, limit=None):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site link check)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read(limit).decode("utf-8", "replace") if limit is None or limit > 1 else r.status


def online():
    bad = []
    for a in APPS:
        try:
            if a["playUrl"]:
                found = re.search(rf'\[\[\["({VERSION})"\]\]', fetch(a["playUrl"] + "&hl=en&gl=US"))
                if not found:
                    bad.append(f"{a['name']}: Google Play page opened but shows no single version; check by hand")
                elif found[1] != a["version"]:
                    bad.append(f"{a['name']}: Google Play has {found[1]}, apps.json has {a['version']}")
            if a["downloadUrl"]:
                latest = json.loads(fetch(a["repositoryUrl"].replace("github.com/", "api.github.com/repos/") + "/releases/latest"))
                asset = next((x for x in latest["assets"] if x["browser_download_url"] == a["downloadUrl"]), None)
                if latest["tag_name"] != "v" + a["version"]:
                    bad.append(f"{a['name']}: latest GitHub release is {latest['tag_name']}, apps.json has {a['version']}")
                elif not asset:
                    bad.append(f"{a['name']}: the download file is not in the latest release")
                elif asset.get("digest") != "sha256:" + a["sha256"]:
                    bad.append(f"{a['name']}: SHA-256 differs from GitHub")
                fetch(a["downloadUrl"], 1)
            if a["downloaderCode"] and SITE + "/" + a["id"] + "/" not in fetch("https://go.aftvnews.com/" + a["downloaderCode"]):
                bad.append(f"{a['name']}: Downloader code {a['downloaderCode']} no longer leads to {SITE}/{a['id']}/")
            print("checked", a["name"])
        except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
            bad.append(f"{a['name']}: could not check ({e})")
    return bad


def main():
    mode = sys.argv[1] if len(sys.argv) == 2 else ""
    if mode == "build":
        for f, text in generate().items():
            if f.read_text("utf-8") != text:
                f.write_text(text, "utf-8")
                print("updated", f.relative_to(ROOT))
        return 0
    if mode not in ("check", "online"):
        print(__doc__)
        return 2
    bad = check() if mode == "check" else online()
    print("\n".join(bad) if bad else f"OK: {len(RELEASED)} released, {len(PENDING)} coming soon")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
