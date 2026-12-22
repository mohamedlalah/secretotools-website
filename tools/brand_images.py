#!/usr/bin/env python3
"""Draws the site icons and the sharing images from tools/site/brand.py. Needs Google Chrome.

    python3 tools/brand_images.py

Run it only when the logo, the headline or the two screenshots change, then run tools/apps.py build.
"""
import base64, struct, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "tools/site"))
import brand as B  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def draw(html, w, h, out):
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "p.html"
        page.write_text("<!doctype html><meta charset=utf-8><style>html,body{margin:0;background:transparent}</style>" + html, "utf-8")
        subprocess.run([CHROME, "--headless=new", "--no-first-run", "--allow-file-access-from-files", f"--user-data-dir={tmp}/u", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=4000", "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={out}", page.as_uri()], check=True, capture_output=True, timeout=60)


def icons():
    folder = ROOT / B.ICONS[1:]
    folder.mkdir(parents=True, exist_ok=True)
    (ROOT / "favicon.svg").write_text(B.favicon(2.2), "utf-8")
    for name, (size, svg) in B.ICON_FILES.items():
        draw(f"<style>svg{{display:block;width:{size}px;height:{size}px}}</style>{svg}", size, size, folder / name)
    (ROOT / "apple-touch-icon.png").write_bytes((folder / "180.png").read_bytes())
    parts = [(n, (folder / f"{n}.png").read_bytes()) for n in (16, 32, 48)]
    at, head, body = 6 + 16 * len(parts), struct.pack("<HHH", 0, 1, len(parts)), b""
    for n, data in parts:
        head += struct.pack("<BBBBHHII", n, n, 0, 0, 1, 32, len(data), at + len(body))
        body += data
    (ROOT / "favicon.ico").write_bytes(head + body)


def share():
    (ROOT / "assets/img/share").mkdir(parents=True, exist_ok=True)
    src = lambda p: (ROOT / p).as_uri()
    face = lambda n, f, w: f"@font-face{{font-family:{n};font-weight:{w};src:url({src('assets/fonts/' + f + '.woff2')})}}"
    for lang, out in B.SHARE.items():
        ar = lang == "ar"
        x, y = ("left", "right") if ar else ("right", "left")
        tile = "<svg xmlns='http://www.w3.org/2000/svg' width='132' height='132' viewBox='0 0 100 100'><path d='M50 1 64 15H85V36L99 50 85 64V85H64L50 99 36 85H15V64L1 50 15 36V15H36Z' fill='#000' fill-opacity='.16' stroke='#f2efe5' stroke-opacity='.11' stroke-width='.7'/></svg>"
        tile = base64.b64encode(tile.encode()).decode()
        star = f'<svg class="s" viewBox="-160 -160 320 320" fill="none" stroke="{B.GOLD}"><g stroke-width="1.6"><path fill="{B.GOLD}" fill-opacity=".08" d="M-106-106H106V106H-106Z"/><path fill="{B.GOLD}" fill-opacity=".08" d="M0-150 150 0 0 150-150 0Z"/></g><g stroke-width=".8" opacity=".6"><path d="M-97-97H97V97H-97Z"/><path d="M0-137 137 0 0 137-137 0Z"/></g></svg>'
        a, b = B.HEADLINE[lang]
        draw(f"""<style>{face('D','bodoni-moda-latin-400','400 700')}{face('A','amiri-arabic-400','400')}{face('T','albert-sans-latin-300','300 700')}
.c{{position:relative;width:1200px;height:630px;overflow:hidden;direction:{'rtl' if ar else 'ltr'};color:{B.IVORY};background:radial-gradient(620px 520px at {'24%' if ar else '76%'} 50%,#164a3d,transparent 75%),{B.DEEP}}}
.z{{position:absolute;inset:0;background:url(data:image/svg+xml;base64,{tile}) 50% 50%;-webkit-mask:linear-gradient({'-90deg' if ar else '90deg'},#0005,#000 60%)}}
.s{{position:absolute;{x}:-20px;top:-12px;width:620px;height:620px}}
.w{{position:absolute;{y}:64px;top:60px;width:300px}}.w svg{{display:block;width:300px;height:auto}}
h1{{position:absolute;{y}:64px;top:{'206px' if ar else '232px'};margin:0;font:{'400 84px/1.35 A' if ar else f'460 {51 if lang == "fr" else 53}px/1.18 D'};letter-spacing:{'0' if ar else '-.015em'};white-space:nowrap}}h1 span{{display:block}}
p{{position:absolute;{y}:64px;bottom:62px;margin:0;font:600 26px/1 T;color:{B.GOLD};direction:ltr}}
.t{{position:absolute;{x}:-46px;top:128px;width:600px;box-sizing:border-box;padding:6px 6px 11px;background:#0b100e;border-radius:7px;box-shadow:0 0 0 1px #46584f,0 40px 70px -20px #000c}}.t img,.m img{{display:block;width:100%}}
.m{{position:absolute;{x}:432px;top:322px;width:178px;box-sizing:border-box;padding:5px;background:#0a0f0d;border-radius:26px;box-shadow:0 0 0 1px #5a6d64,0 26px 44px -8px #000d}}.m img{{border-radius:21px}}</style>
<div class="c"><i class="z"></i>{star}<div class="t"><img src="{src('assets/img/site/store-dark.webp')}"></div><div class="m"><img src="{src('assets/img/site/manager-remote.webp')}"></div>
<div class="w">{B.LOGOS['secretotools-wordmark-on-dark'][0]}</div><h1><span>{a}</span><span>{b}</span></h1><p>secretotools.com</p></div>""", 1200, 630, ROOT / "share.tmp.png")
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", str(ROOT / "share.tmp.png"), "--out", str(ROOT / out[1:])], check=True, capture_output=True)
        (ROOT / "share.tmp.png").unlink()


if __name__ == "__main__":
    icons()
    share()
    print("icons and sharing images drawn")
