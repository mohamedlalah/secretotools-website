"""Website components. App facts come from apps.json, wording from content/<language>/<page>.html."""
import hashlib, json, math, os, re
from html import escape
from html.parser import HTMLParser
SRC=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(SRC)); IMG="/assets/img/site"; FONT="/assets/fonts"; SITE="https://secretotools.com"
DATA=json.load(open(f"{ROOT}/apps.json",encoding="utf-8")); APPS={a["id"]:a for a in DATA["apps"]}
FAMILY={"tv":["secretotools-tv","secreto-hub","secreto-tv-store","secreto-tv-launcher","secreto-tv-shortcuts","secreto-tv-screen-test","secreto-tv-cleaner","remouse"],"mobile":["secreto-tv-manager"],"pc":["secretoboot"],"soon":["secreto-prayer-clock"]}
assert sorted(sum(FAMILY.values(),[]))==sorted(APPS), "an app in apps.json has no family"
L="en"
def setlang(l):
    global L; L=l
def _(en,fr,ar): return {"en":en,"fr":fr,"ar":ar}[L]
# ---------- reading the current pages ----------
VOID={"img","br","hr","input","meta","link","source"}
class N:
    def __init__(s,tag,attrs=()): s.tag=tag; s.a=dict(attrs); s.k=[]
    def walk(s):
        for c in s.k:
            if isinstance(c,N): yield c; yield from c.walk()
    def match(s,q):
        t,_,rest=q.partition(".");
        if q.startswith("#"): return s.a.get("id")==q[1:]
        return (not t or s.tag==t) and (not rest or all(x in (s.a.get("class") or "").split() for x in rest.split(".")))
    def all(s,q): return [n for n in s.walk() if n.match(q)]
    def one(s,q,i=0):
        r=s.all(q)
        if len(r)<=i: raise KeyError(f"{q}[{i}] not found")
        return r[i]
    def text(s): return re.sub(r"\s*[→←]\s*$","",re.sub(r"\s+"," ","".join(c if isinstance(c,str) else c.text() for c in s.k)).strip())
    def html(s):
        o=""
        for c in s.k:
            if isinstance(c,str): o+=escape(c,quote=False); continue
            at="".join(f' {k}="{escape(v or "")}"' for k,v in c.a.items() if k not in("class","style","id")); o+=f"<{c.tag}{at}>"+("" if c.tag in VOID else c.html()+f"</{c.tag}>")
        return re.sub(r"\s*[→←]\s*$","",o.strip())
class Reader(HTMLParser):
    def __init__(s): super().__init__(); s.root=N("root"); s.st=[s.root]
    def handle_starttag(s,t,a):
        n=N(t,a); s.st[-1].k.append(n)
        if t not in VOID: s.st.append(n)
    def handle_startendtag(s,t,a): s.st[-1].k.append(N(t,a))
    def handle_endtag(s,t):
        if t in VOID: return
        while len(s.st)>1:
            if s.st.pop().tag==t: break
    def handle_data(s,d): s.st[-1].k.append(d)
_cache={}
def fill(t):
    "{v:app-id} in a content file becomes that app's version"
    return re.sub(r"\{v:([\w-]+)\}",lambda m:APPS[m[1]]["version"],t)
def cfile(path,lang=None): return f"{SRC}/content/{lang or L}/{path.strip('/') or 'index'}.html"
def raw(path,lang=None): return fill(open(cfile(path,lang),encoding="utf-8").read())
def old(path,lang=None):
    k=(path,lang or L)
    if k not in _cache: r=Reader(); r.feed(raw(path,lang)); _cache[k]=r.root.one("main")
    return _cache[k]
# ---------- links ----------
def u(p): return p if L=="en" else f"/{L}{p}"
def relink(html):
    "old Launcher links go straight to the page of their language"
    return re.sub(r'href="/secreto-tv-launcher/\?lang=(en|fr|ar)"',lambda m:f'href="{"" if m[1]=="en" else "/"+m[1]}/products/secreto-tv-launcher/"',html)
# ---------- apps ----------
def page(a): return a["pages"][L]
def name(a): return f"<bdi>{escape(a['name'])}</bdi>"
def desc(a): return escape(a["description"][L])
def note(a): return escape(a["note"][L]) if a["note"] else ""
def plat(a): return escape(a["platforms"][L])
def kind(a): return "soon" if a["status"]!="released" else {"google-play":"play","github-apk":"apk","github-windows":"pc"}[a["channel"]]
def source(a): return {"play":"Google Play","apk":_("APK on GitHub","APK sur GitHub","APK على GitHub"),"pc":_("Windows ZIP on GitHub","ZIP Windows sur GitHub","ملف ZIP لنظام Windows على GitHub"),"soon":_("Coming soon to Google Play","Bientôt sur Google Play","قريبًا على Google Play")}[kind(a)]
def action(a): return {"play":_("Get it on Google Play","Obtenir sur Google Play","احصل عليه من Google Play"),"apk":_("Download APK","Télécharger l’APK","تنزيل ملف APK"),"pc":_("Download for Windows","Télécharger pour Windows","تنزيل لنظام Windows")}.get(kind(a),"")
def link(a): return a["playUrl"] or a["downloadUrl"]
def version(a): return f'{_("Version","Version","الإصدار")} <bdi>{a["version"]}</bdi>' if a["version"] else ""
def family(i): return next(k for k,v in FAMILY.items() if i in v)
def famname(k): return {"tv":_("Android TV and Google TV","Android TV et Google TV","Android TV وGoogle TV"),"mobile":_("Mobile","Mobile","الهاتف"),"pc":_("Windows and PC tools","Windows et outils PC","أدوات Windows والحاسوب"),"soon":_("Coming soon","Bientôt disponible","قريبًا")}[k]
RASTER={"secretotools-tv","secreto-hub","secreto-tv-shortcuts","secreto-tv-store","secreto-tv-manager","secreto-prayer-clock","secretoboot"}
def icon(a,n=56): return f'<img class="ico" src="{IMG+"/icon-"+a["id"]+".webp" if a["id"] in RASTER else a["icon"]}" width="{n}" height="{n}" alt="" loading="lazy" decoding="async">'
# ---------- small parts ----------
def svg(p,n=20): return f'<svg class="i" viewBox="0 0 24 24" width="{n}" height="{n}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
ICON={"play":svg('<path d="M7 4.5v15l12-7.5z"/>'),"apk":svg('<path d="M12 3 20 7.5v9L12 21l-8-4.500v-9zM4 7.500 12 12l8-4.500M12 12v9"/>'),"pc":svg('<path d="M4 5h16v11H4zM9 20h6M12 16v4"/>'),"soon":svg('<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>'),"copy":svg('<path d="M9 9h11v11H9zM5 15H4V4h11v1"/>',18),"search":svg('<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>')}
ARROW='<svg class="arr" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3 8h9M8.500 4 12.500 8l-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STAR='<i class="st" aria-hidden="true"></i>'
def btn(a,cls=""):
    if not link(a): return f'<span class="soon">{ICON["soon"]}{source(a)}</span>'
    return f'<a class="btn {cls}" href="{escape(link(a))}" rel="noopener noreferrer" aria-label="{escape(action(a))}: {escape(a["name"])}">{action(a)}</a>'
def more(a):
    t=_("Details","Détails","التفاصيل"); return f'<a class="more" href="{page(a)}" aria-label="{t}: {escape(a["name"])}">{t}{ARROW}</a>'
def go(h,t,cls="more"): return f'<a class="{cls}" href="{escape(h)}">{t}{ARROW if cls=="more" else ""}</a>'
def status(a): return f'<span class="chip c-{kind(a)}">{ICON[kind(a)]}{source(a)}</span>'
def facts(a): return "" if kind(a)=="soon" else f'<p class="meta">{version(a)+" · " if a["version"] else ""}{source(a)}</p>'
def actions(a,cls="",details=True): return f'<p class="ra">{btn(a,cls)}{more(a) if details else ""}</p>'
def product(a,short=None,credit="",n=56,h="h3",cls=""):
    "the one product structure used everywhere: icon, name, description, credit or caution, facts, official download, details"
    return f'<div class="prod">{icon(a,n)}<{h}>{name(a)}</{h}><p>{short or desc(a)}</p>{f"<p class=note>{credit}</p>" if credit else ""}{facts(a)}{actions(a,cls)}</div>'
def shot(n,alt,sizes="100vw",eager=False,cls=""):
    p=f"{IMG}/{n}"; return f'<img class="{cls}" src="{p}-800.webp" srcset="{p}-800.webp 800w, {p}.webp 1440w" sizes="{sizes}" width="1440" height="810" alt="{escape(alt)}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async">'
def tv(inner,cls=""): return f'<div class="tv {cls}"><div class="screen">{inner}</div></div>'
PH={"manager-welcome":1214,"manager-about":1244}
def phone(n,alt,cls="",eager=False): return f'<span class="phone {cls}"><img src="{IMG}/{n}.webp" width="560" height="{PH.get(n,1213)}" alt="{escape(alt)}"{"" if eager else " loading=lazy"} decoding="async"></span>'
def gallery(items,cls=""):
    "items: (image name, caption, kind) ; opens full size in an accessible dialog, works as plain links without JavaScript"
    o=""
    for n,cap,k in items: o+=f'<figure><a href="{IMG}/{n}.webp" data-zoom>{shot(n,cap,"(min-width:1000px) 620px, 92vw") if k=="tv" else phone(n,cap)}</a><figcaption>{cap}</figcaption></figure>'
    return f'<div class="gal {cls}" data-gallery>{o}</div>'
def faq(ds): return '<div class="faq">'+"".join(f"<details><summary>{d.one('summary').text()}</summary>{''.join('<p>'+p.html()+'</p>' for p in d.all('p'))}</details>" for d in ds)+"</div>"
def sha(v,label): return f'<div class="sha"><p>{label}</p><code dir="ltr">{v}</code><button type="button" class="copy" data-copy="{v}">{ICON["copy"]}<span>{_("Copy","Copier","نسخ")}</span></button></div>'
def code(d): return f'<div class="code" role="img" aria-label="{d}">'+"".join(f"<i>{c}</i>" for c in d)+"</div>"
def crumbs(*items):
    o="".join(f'<li>{go(h,t,"") if h else f"<span aria-current=page>{t}</span>"}</li>' for t,h in items)
    return f'<nav class="crumbs" aria-label="{_("Breadcrumb","Fil d’Ariane","مسار التصفح")}"><ol><li><a href="{u("/")}">{_("Home","Accueil","الرئيسية")}</a></li>{o}</ol></nav>'
def band(crumb,h1,lead,extra="",side="",cls=""): return f'<section class="band {cls}"><i class="relief" aria-hidden="true"></i><div class="wrap"><div class="bt">{crumb}<h1 class="title">{h1}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{extra}</div>{side}</div></section>'
def ring(R,rot):
    p=[]
    for k in range(16):
        r=R if k%2==0 else R*math.cos(math.pi/4)/math.cos(math.pi/8); a=math.radians(rot+k*22.5-90); p.append(f"{r*math.cos(a):.1f} {r*math.sin(a):.1f}")
    return "M"+"L".join(p)+"Z"
def medallion():
    s="M50 1 64 15H85V36L99 50 85 64V85H64L50 99 36 85H15V64L1 50 15 36V15H36Z"; i="M50 21 58.500 29.500H70.500V41.500L79 50 70.500 58.500V70.500H58.500L50 79 41.500 70.500H29.500V58.500L21 50 29.500 41.500V29.500H41.500Z"
    return f'<svg class="medal" viewBox="-505 -505 1010 1010" aria-hidden="true"><defs><pattern id="zl" width="100" height="100" patternUnits="userSpaceOnUse" patternTransform="translate(-50 -50)"><path d="{s}"/><path class="in" d="{i}"/></pattern></defs><path class="fill" d="{ring(478,0)}"/><path class="lace" fill="url(#zl)" d="{ring(478,0)}"/><path class="edge" pathLength="1" d="{ring(500,0)}"/><path class="edge thin" d="{ring(478,0)}"/></svg>'
MARK='<svg class="mark" viewBox="-16 -16 32 32" width="30" height="30" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2"><rect x="-9.6" y="-9.6" width="19.2" height="19.2"/><rect x="-9.6" y="-9.6" width="19.2" height="19.2" transform="rotate(45)"/></g><circle r="2.6" fill="currentColor"/></svg>'
WORD='<bdi class="word"><b>Secreto</b>Tools</bdi>'
# ---------- frame ----------
def nav_items(): return [("/products/",_("Products","Produits","المنتجات")),("/downloads/",_("Downloads","Téléchargements","التنزيلات")),("/journal/",_("Journal","Journal","المجلة")),("/about/",_("About","À propos","حول")),("/support/",_("Support","Assistance","الدعم"))]
def header(path,solid):
    here=path; path="/" if path=="/404" else path
    ln="".join(f'<a href="{u(p)}"{" aria-current=page" if p==here else " class=in" if path.startswith(p) else ""}>{t}</a>' for p,t in nav_items())
    lg="".join(f'<a href="{"" if c=="en" else "/"+c}{path}" lang="{c}" hreflang="{c}" aria-label="{f}"{" aria-current=page" if c==L else ""}>{t}</a>' for c,t,f in(("en","EN","EN, English"),("fr","FR","FR, Français"),("ar","ع","ع، العربية")))
    return f'<a class="skip" href="#main">{_("Skip to content","Aller au contenu","انتقل إلى المحتوى")}</a><header class="top{" solid" if solid else ""}"><div class="wrap"><a class="brand" href="{u("/")}" aria-label="{_("SecretoTools home","SecretoTools, accueil","SecretoTools، الرئيسية")}">{MARK}{WORD}</a><button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span class="sr">{_("Menu","Menu","القائمة")}</span><i></i><i></i></button><nav id="menu" aria-label="{_("Primary","Principale","الرئيسية")}">{ln}<div class="langs" role="group" aria-label="{_("Language","Langue","اللغة")}">{lg}</div></nav></div></header>'
def footer():
    cols=[(_("Products","Produits","المنتجات"),[("/products/",_("All products","Tous les produits","كل المنتجات")),("/downloads/",_("Downloads","Téléchargements","التنزيلات")),("/timeline/",_("Timeline","Feuille de route","الخط الزمني")),("/changelog/",_("Changelog","Journal des modifications","سجل التغييرات"))]),
     (_("Studio","Studio","الاستوديو"),[("/about/",_("About","À propos","حول")),("/developer/",_("Developer Center","Centre développeur","مركز المطور")),("/journal/",_("Engineering Journal","Journal d’ingénierie","المجلة الهندسية")),("/press/",_("Press Kit","Kit presse","الحزمة الصحفية"))]),
     (_("Help","Aide","المساعدة"),[("/support/",_("Support","Assistance","الدعم")),("/contact/",_("Contact","Contact","اتصل بنا")),("/privacy-policy/",_("Privacy","Confidentialité","الخصوصية")),("/terms/",_("Terms","Conditions","الشروط"))])]
    c="".join(f'<div><h2>{h}</h2><ul>'+"".join(f'<li><a href="{u(p)}">{t}</a></li>' for p,t in ls)+'</ul></div>' for h,ls in cols)
    return f'<footer class="foot"><div class="wrap"><div class="footgrid"><div class="fbrand">{MARK}<strong>{WORD}</strong><p>{_("Software for Android TV, Google TV, mobile and Windows.","Des logiciels pour Android TV, Google TV, mobile et Windows.","برمجيات لأجهزة Android TV وGoogle TV والهواتف وWindows.")}</p></div><nav aria-label="{_("Footer","Pied de page","تذييل الصفحة")}">{c}</nav></div><p class="legal">© 2026 SecretoTools / Mohamed LALAH. {_("All rights reserved.","Tous droits réservés.","جميع الحقوق محفوظة.")}</p></div></footer>'
def ld(d): return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(",",":"))+"</script>"
def schema(a,l=None):
    l=l or L; return {"@type":"SoftwareApplication","name":a["name"],"applicationCategory":"UtilitiesApplication","operatingSystem":a["operatingSystem"],"softwareVersion":a["version"],"downloadUrl":a["playUrl"] or a["downloadUrl"],"url":SITE+a["pages"][l],"image":SITE+a["icon"],"offers":{"@type":"Offer","price":"0","priceCurrency":"USD","availability":"https://schema.org/InStock"},"publisher":{"@type":"Organization","name":"SecretoTools","url":SITE+"/"}}
RELEASED=[a for a in DATA["apps"] if a["status"]=="released"]; PENDING=[a for a in DATA["apps"] if a["status"]!="released"]
def fresh(m):
    "structured data: app lists come from apps.json, versions and links are never typed by hand"
    d=json.loads(m[1]); names={a["name"]:a for a in RELEASED}
    if "@graph" in d and any(x.get("@type")=="SoftwareApplication" for x in d["@graph"]) and len(d["@graph"])>5: d["@graph"]=[x for x in d["@graph"] if x.get("@type")!="SoftwareApplication"]+[schema(a) for a in RELEASED]
    me=d.get("mainEntity")
    if isinstance(me,dict) and me.get("@type")=="ItemList" and "SoftwareApplication" in str(d["mainEntity"]): d["mainEntity"]["itemListElement"]=[{"@type":"ListItem","position":i,"item":schema(a)} for i,a in enumerate(RELEASED,1)]
    def walk(x):
        if isinstance(x,list): [walk(y) for y in x]
        elif isinstance(x,dict):
            a=names.get(x.get("name")) if x.get("@type")=="SoftwareApplication" else None
            if a:
                if "softwareVersion" in x: x["softwareVersion"]=a["version"]
                if "downloadUrl" in x: x["downloadUrl"]=a["playUrl"] or a["downloadUrl"]
                if "url" in x: x["url"]=SITE+a["pages"][L] if "#" not in a["pages"][L] else x["url"]
            [walk(y) for y in x.values()]
    walk(d); return ld(d)
def alternates(path): return "".join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{"" if l=="en" else "/"+l}{path}">' for h,l in(("en","en"),("fr","fr"),("ar","ar"),("x-default","en")))
# sharing images: these pages show their own product, every other page shows the SecretoTools image of its language
OWN={"/products/secretotools-tv/":("og-cover-v3.webp",1200,630),"/products/secreto-tv-store/":("tv-store/og.png",1280,640),"/products/secreto-tv-shortcuts/":("tv-shortcuts/main.webp",1280,720),"/products/secreto-tv-screen-test/":("tv-screen-test/banner.webp",1280,720),"/products/secreto-tv-cleaner/":("tv-cleaner/banner.webp",1280,721),"/products/secreto-tv-launcher/":("../../secreto-tv-launcher/assets/launcher-fireplace-home.webp",1920,1080),"/products/secreto-prayer-clock/":("prayer-clock/clock-screensaver-en.webp",1600,900)}
def sharing(head,path):
    import brand
    path="/products/secreto-tv-launcher/" if path=="/secreto-tv-launcher/" else path
    head=re.sub(r'<meta\b[^>]*"(?:og:image(?::\w+)?|twitter:(?:image(?::alt)?|card))"[^>]*>\s*',"",head)
    own=OWN.get(path)
    if own: f,w,h=own; f="/assets/img/"+f if ".." not in f else "/"+f.replace("../","") ; alt=re.search(r"<title>(.*?)</title>",head,re.S)[1].strip()
    else: f,w,h=brand.SHARE[L],1200,630; alt="SecretoTools. "+" ".join(brand.HEADLINE[L])
    og="".join(f'<meta property="og:image{k}" content="{v}">' for k,v in(("",SITE+f),(":width",w),(":height",h),(":alt",alt)))
    return head+og+f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE+f}"><meta name="twitter:image:alt" content="{alt}">'
def seo(*a,**k): return sharing(tags(*a,**k),a[0])
def tags(path,src,title,description,image="",data=None):
    "title, description, sharing tags, canonical, language links and structured data"
    if src:
        h=raw(src).split("</head>")[0].split("<head>")[1]; h=re.sub(r'<script type="application/ld\+json">(.*?)</script>',fresh,h,flags=re.S); return h.replace("\n","")+(ld(data) if data else "")
    im=SITE+(image or "/st.png"); loc={"en":"en_US","fr":"fr_FR","ar":"ar_MA"}; t,d=escape(title),escape(description)
    og="".join(f'<meta property="og:{k}" content="{v}">' for k,v in(("type","website"),("site_name","SecretoTools"),("title",t),("description",d),("url",SITE+u(path)),("image",im),("locale",loc[L])))+"".join(f'<meta property="og:locale:alternate" content="{v}">' for k,v in loc.items() if k!=L)
    tw="".join(f'<meta name="twitter:{k}" content="{v}">' for k,v in(("card","summary_large_image"),("title",t),("description",d),("image",im)))
    return f'<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{SITE}{u(path)}">{alternates(path)}{og}{tw}{ld(data) if data else ""}'
def crumbdata(*items): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i,"name":n,"item":SITE+p} for i,(n,p) in enumerate(((_("Home","Accueil","الرئيسية"),u("/")),*items),1)]}
def tidy(m):
    "keep SHA-256 on one line, and 64-bit or 8.0+ in the right order inside Arabic text"
    t=re.sub(r"SHA-256",r'<bdi class="nb">SHA-256</bdi>',m[0]); return re.sub(r"(\d+-bit|\d+\.\d+\+)",r'<bdi class="nb" dir="ltr">\1</bdi>',t) if L=="ar" else t
def ver(f): return hashlib.sha256(open(f"{ROOT}/{f}","rb").read()).hexdigest()[:8]
def doc(path,body,src=None,title="",description="",solid=False,css=(),js=(),cls="",preload="",image="",data=None,head=""):
    f=["ibm-plex-sans-arabic-arabic-400","ibm-plex-sans-arabic-arabic-600"]+(["amiri-arabic-400"] if path=="/" else []) if L=="ar" else ["bodoni-moda-latin-400","albert-sans-latin-300"]
    pl="".join(f'<link rel="preload" href="{FONT}/{x}.woff2" as="font" type="font/woff2" crossorigin>' for x in f)
    st="".join(f'<link rel="stylesheet" href="/assets/css/{c}.css?v={ver(f"assets/css/{c}.css")}">' for c in("site",*css)); sc="".join(f'<script src="/assets/js/{c}.js?v={ver(f"assets/js/{c}.js")}" defer></script>' for c in("site",*js))
    body=re.sub(r">[^<]+<",tidy,body.split('<script type="application/json"',1)[0])+("".join('<script type="application/json"'+x for x in body.split('<script type="application/json"',1)[1:]))
    return relink(f'<!doctype html>\n<html lang="{L}" dir="{"rtl" if L=="ar" else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">{head}{seo(path,src,title,description,image,data)}<meta name="theme-color" content="#071c18"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">{pl}{preload}{st}{sc}</head><body class="{cls}">{header(path,solid)}<main id="main">{body}</main>{footer()}</body></html>')
# ---------- parts for product pages ----------
def release(a,extra=""):
    "the official download panel, identical on every product page"
    n=note(a); x=""
    if a["releaseUrl"]: x+=go(a["releaseUrl"],_("Release notes on GitHub","Notes de version sur GitHub","ملاحظات الإصدار على GitHub"))
    if a["repositoryUrl"]: x+=go(a["repositoryUrl"],_("Source code","Code source","الكود المصدري"))
    rows=[(_("Version","Version","الإصدار"),f'<bdi>{a["version"]}</bdi>'),(_("Works on","Fonctionne sur","يعمل على"),plat(a)),(_("Official source","Source officielle","المصدر الرسمي"),source(a))]
    if a["identifier"]: rows.append((_("Package name","Nom du paquet","اسم الحزمة"),f'<bdi class="id">{a["identifier"]}</bdi>'))
    d="".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in rows)
    s=sha(a["sha256"],"SHA-256") if a["sha256"] else ""
    return f'<section class="sec green on-dark get" id="get"><div class="wrap"><div class="gt">{icon(a,84)}<div><h2 class="title">{_("Official download","Téléchargement officiel","التنزيل الرسمي")}</h2><p>{name(a)}</p></div></div><dl class="facts">{d}</dl><div class="ga"><p class="ra">{btn(a)}{x}{extra}</p>{f"<p class=warn>{n}</p>" if n else ""}{s}</div></div></section>'
def h2(t,p="",cls=""): return f'<div class="shead {cls}"><h2 class="title">{t}</h2>{f"<p>{p}</p>" if p else ""}</div>'
def lines(items,cls="",h="h3"): return f'<ul class="lines {cls}">'+"".join(f"<li><{h}>{t}</{h}><p>{p}</p></li>" for t,p in items)+"</ul>"
def pairs(nodes,h="h3"): return [(n.one(h).html(),n.one("p").html()) for n in nodes]
def ticks(items): return '<ul class="ticks">'+"".join(f"<li><span>{x}</span></li>" for x in items)+"</ul>"
def steps(items): return '<ol class="steps">'+"".join(f"<li><div>{x}</div></li>" for x in items)+"</ol>"
def sec(cls,inner,id=""): return f'<section class="sec {cls}"{f" id={id}" if id else ""}><div class="wrap">{inner}</div></section>'
def pcrumb(t): return crumbs((_("Products","Produits","المنتجات"),u("/products/")),(t,None))
def hero(a,h1,lead,side,cls="",extra=""):
    return f'<section class="phero on-dark {cls}"><i class="relief" aria-hidden="true"></i><div class="wrap"><div class="pt">{pcrumb(name(a))}<div class="pn">{icon(a,72)}<h1 class="title">{h1}</h1></div><p class="lead">{lead}</p>{facts(a)}<p class="ra">{btn(a)}{extra}</p></div><div class="ps">{side}</div></div></section>'
def document(path,crumb,h1,lead,sections,src=None,title="",description="",intro="",after="",image="",data=None):
    "readable template for policies, terms and guides: contents list beside one text column"
    toc="".join(f'<li><a href="#s{i}">{t}</a></li>' for i,(t,_x) in enumerate(sections,1)); b="".join(f'<h2 id="s{i}">{t}</h2>{x}' for i,(t,x) in enumerate(sections,1))
    return doc(path,f'<div class="docpage white"><div class="wrap">{crumb}<div class="dh"><h1 class="title">{h1}</h1><p>{lead}</p></div><div class="dg"><nav class="toc" aria-label="{_("On this page","Sur cette page","في هذه الصفحة")}"><p>{_("On this page","Sur cette page","في هذه الصفحة")}</p><ol>{toc}</ol></nav><div class="prose">{intro}{b}</div></div></div></div>{after}',src=src,title=title,description=description,image=image,data=data,solid=True,css=("inner",))
