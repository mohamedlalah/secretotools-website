#!/usr/bin/env python3
"""Builds the downloadable Press Kit from the brand file, apps.json and the page texts.

    python3 tools/press_kit.py          texts and ZIP, from the logo files already in assets/press-kit/
    python3 tools/press_kit.py logos    first draws the SVG and PNG logos again (needs Google Chrome)

After an app release, run it without "logos": the ZIP keeps its name and gets the new facts.
tools/apps.py check says when that is needed. If the identity itself changes, raise VERSION in
tools/site/brand.py and run "logos": the earlier kits stay in assets/ as history.
"""
import html, re, subprocess, sys, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "tools/site"))
import brand, core as C  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / brand.DIR[1:]
SHOTS = {f"secretotools-tv/{n}.webp": f"assets/img/{n}.webp" for n in "home scan device network storage apps streaming status about codecs".split()}
SHOTS |= {"secreto-hub/receiver-running.webp": "assets/img/site/hub-run.webp", "secreto-hub/home.webp": "assets/img/site/hub-home.webp",
          "secreto-tv-shortcuts/main.webp": "assets/img/tv-shortcuts/main.webp", "secreto-tv-screen-test/home.webp": "assets/img/site/screentest-home.webp",
          "secreto-tv-store/discover-dark.webp": "assets/img/tv-store/en-discover-dark.webp", "secreto-tv-store/discover-light.webp": "assets/img/tv-store/en-discover-light.webp",
          "secreto-tv-launcher/wallpaper-studio.webp": "assets/img/site/launcher-studio.webp", "secreto-tv-cleaner/dashboard.webp": "assets/img/site/cleaner-dashboard.webp",
          "secreto-tv-manager/remote.png": "assets/img/tv-manager/secreto-remote.png"}


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\u00a0", " ").strip()


def texts():
    "{file name in the ZIP: text}, all from the central sources"
    from pages.home import YEARS, bio
    out = {}
    for lang in ("en", "fr", "ar"):
        C.setlang(lang)
        _ = C._
        press = C.old("/press/")
        about = [f"SECRETOTOOLS\nhttps://secretotools.com{C.u('/')}\n"]
        for a in press.one("div.press-copy-grid").all("article"):
            about.append(a.one("h3").text().upper() + "\n\n" + "\n\n".join(p.text() for p in a.all("p")) + "\n")
        about.append("MOHAMED LALAH\n" + press.one("p.founder-role").text() + "\n\n" + plain(YEARS()) + "\n\n" + "\n\n".join(bio()) + "\n")
        out[f"texts/about-{lang}.txt"] = "\n".join(about)
        rows = [_("Public applications", "Applications publiques", "التطبيقات المنشورة") + "\nhttps://secretotools.com" + C.u("/downloads/") + "\n"]
        for a in C.RELEASED:
            rows.append("\n".join(filter(None, [f"{a['name']} {a['version']}  ({a['releasedOn']})", a["description"][lang], f"{a['category'][lang]} · {a['platforms'][lang]}", a["playUrl"] or a["releaseUrl"], "https://secretotools.com" + a["pages"][lang], "SHA-256: " + a["sha256"] if a["sha256"] else "", a["note"][lang] if a["note"] else ""])) + "\n")
        out[f"texts/applications-{lang}.txt"] = "\n".join(rows)
        do, dont = brand.rules()
        g = [_("SecretoTools brand guidelines", "Charte de la marque SecretoTools", "دليل استخدام علامة SecretoTools") + f" {brand.VERSION}\n", _("DO", "À FAIRE", "افعل")] + ["+ " + x for x in do] + ["", _("DO NOT", "À ÉVITER", "لا تفعل")] + ["- " + x for x in dont]
        g += ["", _("COLOURS", "COULEURS", "الألوان")] + [f"{h}  {n}: {t}" for h, n, t in brand.palette()] + ["", _("TYPEFACES", "TYPOGRAPHIE", "الخطوط")] + [f"{n}: {t}" for n, t, _s, _c in brand.typefaces()]
        out[f"brand/guidelines-{lang}.txt"] = "\n".join(g) + "\n"
    C.setlang("en")
    out["README.txt"] = f"""SecretoTools Press Kit v{brand.VERSION}
https://secretotools.com/press/
Media contact: support@secretotools.com

logos/        SecretoTools wordmark and eight-point star, SVG and transparent PNG, for dark and light backgrounds
brand/        logo, colour and typeface rules in English, French and Arabic
icons/        official icon of every public application, unchanged
screenshots/  real application screens
founder/      founder portrait
texts/        brand description, founder biography and application facts in English, French and Arabic

The former identity (blue) is in Press Kit v3.7, kept at
https://secretotools.com/assets/downloads/secretotools-press-assets-v3.7.zip

Remouse Multilingual is based on the open-source Remouse project by zy0816 (MIT license).

These files may be used for editorial coverage, product reviews and factual references to SecretoTools.
Do not alter the logos, imply endorsement, or use the files in a misleading or unlawful way.
"""
    return out


def files():
    "{file name in the ZIP: bytes}"
    out = {n: t.encode("utf-8") for n, t in texts().items()}
    for f in sorted((OUT / "logos").glob("*.*")):
        out["logos/" + f.name] = f.read_bytes()
    for a in C.RELEASED:
        p = ROOT / a["icon"][1:]
        out[f"icons/{a['id']}{p.suffix}"] = p.read_bytes()
    for n, p in SHOTS.items():
        out["screenshots/" + n] = (ROOT / p).read_bytes()
    out["founder/mohamed-lalah.webp"] = (ROOT / "assets/press-kit/founder/mohamed-lalah-founder.webp").read_bytes()
    return dict(sorted(out.items()))


def behind():
    "names in the published ZIP that differ from the current sources"
    z = ROOT / brand.ZIP[1:]
    if not z.is_file():
        return ["the ZIP itself"]
    with zipfile.ZipFile(z) as old:
        have = {n: old.read(n) for n in old.namelist()}
    now = files()
    return sorted(n for n in have.keys() | now.keys() if have.get(n) != now.get(n))


def logos():
    (OUT / "logos").mkdir(parents=True, exist_ok=True)
    for name, (svg, width) in brand.LOGOS.items():
        (OUT / f"logos/{name}.svg").write_text(svg, "utf-8")
        w, h = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).groups())
        height = round(width * h / w)
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "p.html"
            page.write_text(f'<!doctype html><style>html,body{{margin:0;background:transparent}}svg{{display:block;width:{width}px;height:{height}px}}</style>{svg}', "utf-8")
            subprocess.run([CHROME, "--headless=new", "--no-first-run", f"--user-data-dir={tmp}/u", "--hide-scrollbars", "--default-background-color=00000000", f"--window-size={width},{height}", f"--screenshot={OUT}/logos/{name}.png", page.as_uri()], check=True, capture_output=True, timeout=60)
        print("drew", name, f"{width}x{height}")


def main():
    if sys.argv[1:] == ["logos"]:
        logos()
    elif sys.argv[1:]:
        print(__doc__)
        return 2
    z = ROOT / brand.ZIP[1:]
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for n, data in files().items():
            i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0))
            i.external_attr = 0o644 << 16
            out.writestr(i, data, zipfile.ZIP_DEFLATED, 9)
    print(z.relative_to(ROOT), z.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
