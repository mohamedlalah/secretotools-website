"""Generates every page of the website from content/, apps.json and the page modules. Standard library only.
Used by tools/apps.py (build and check); nothing here runs on the visitor's side."""
import importlib, os, sys
sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE]
import core as C
MODS=[importlib.import_module("pages."+n) for n in("home","catalogue","apps","tvapps","studio","company","legacy")]
def target(lang,path):
    "file that serves an address: /x/ -> x/index.html, /beta -> beta.html"
    p=path.strip("/"); f=("" if lang=="en" else lang+"/")+(p+"/index.html" if path.endswith("/") and p else p+".html" if p else "index.html"); return f
# Section addresses of the former website. Other sites and saved links may point at them.
GET='<section class="sec green on-dark get"'
KEEP={"index.html":{"products":'<section id="apps"|id="apps"'},"products/index.html":{"windows":'<section class="fam" id="f-pc"'},"downloads/index.html":{"apk":'<section class="dlg" id="d-tv"',"windows":'<section class="dlg" id="d-pc"'},
 "products/secretotools-tv/index.html":{"screenshots":'<section class="sec ivory"'},"products/secreto-tv-store/index.html":{"download":GET},"products/secreto-tv-manager/index.html":{"download":GET,"download-status":GET,"release-availability":GET},"journal/index.html":{"latest":'<section class="sec'}}
def keep(f,h):
    for id,mark in KEEP.get(f.removeprefix("fr/").removeprefix("ar/"),{}).items():
        i=h.rfind("<",0,h.index(mark.split("|")[-1])+1); h=h[:i]+f'<span class="anch" id="{id}"></span>'+h[i:]
    return h
def generate():
    "{file: html} for the whole website"
    out={}
    for l in("en","fr","ar"):
        C.setlang(l)
        for m in MODS:
            for p in m.paths():
                f=target(l,p); assert f not in out,f; out[f]=keep(f,m.render(p))
    for f,h in importlib.import_module("pages.legacy").single().items(): out[f]=h
    return out
