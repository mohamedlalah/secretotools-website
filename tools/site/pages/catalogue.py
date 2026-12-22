"""Products catalogue and downloads centre."""
import core as C
import re
from core import *
from pages.home import catalog
def paths(): return ["/products/","/downloads/"]
def render(path): return products() if path=="/products/" else downloads()
def extra(i):
    "feature lists missing from some current cards; raises for any app not listed here, so one app never shows another app's features"
    _=C._
    if i=="secreto-tv-manager": return [x.one("h3").html() for x in old("/products/secreto-tv-manager/").all("article.manager-panel")[:4]]
    no=_("No account, advertising or analytics SDKs","Sans compte, sans SDK publicitaire ni d’analyse","دون حساب، ودون حزم إعلانات أو تحليلات")
    return {"secreto-tv-shortcuts":[_("15 focused system shortcuts","15 raccourcis système ciblés","15 اختصارًا لإعدادات النظام"),_("Wi-Fi, Bluetooth, apps and storage access","Accès au Wi-Fi, au Bluetooth, aux applications et au stockage","الوصول إلى Wi-Fi وBluetooth والتطبيقات والتخزين"),_("Accessibility, developer and input settings","Réglages d’accessibilité, de développement et de saisie","إعدادات إمكانية الوصول والمطور والإدخال"),no],
     "secreto-tv-screen-test":[_("8 focused screen tools","8 outils d’écran ciblés","8 أدوات مخصصة للشاشة"),_("6 full-screen visual tests","6 tests visuels en plein écran","6 اختبارات بصرية بملء الشاشة"),_("Display information","Informations d’affichage","معلومات العرض"),no]}[i]
def products():
    _=C._; m=old("/products/"); hd=m.one("section.page-hero"); g=""
    for k,ids in FAMILY.items():
        r=""
        for i in ids:
            a=APPS[i]; c=catalog(i); lis=[x.html() for x in c.all("li")] or extra(i)
            r+=f'<li id="{i}">{icon(a,72)}<div class="cm"><h3>{name(a)}</h3><p>{c.one("p.lead-small").html() if c.all("p.lead-small") else desc(a)}</p></div>{ticks(lis)}<div class="ca">{facts(a)}{actions(a,"sm")}</div></li>'
        g+=f'<section class="fam" id="f-{k}"><h2 class="gh">{STAR}{famname(k)}</h2><ul class="cat">{r}</ul></section>'
    fu=next(a for a in m.all("article") if "future-card" in a.a.get("class","")); g+=f'<div class="notice wide"><h2 class="h4">{fu.one("h2").html()}</h2><p>{fu.one("p").html()}</p>{go(u("/timeline/"),fu.one("a").html())}</div>'
    j="".join(f'<li><a href="#f-{k}">{famname(k)}<span>{len(v)}</span></a></li>' for k,v in FAMILY.items())
    pr=[(x.one("strong").text(),x.one("p").html()) for x in m.all("section.section.soft")[-1].all("article")]
    b=band(crumbs((_("Products","Produits","المنتجات"),None)),hd.one("h1").html(),hd.all("p")[0].html(),f'<ul class="jump count" aria-label="{_("App families","Familles d’applications","مجموعات التطبيقات")}">{j}</ul>',cls="on-dark")
    return doc(path_:="/products/",b+sec("ivory catpage",g)+sec("green on-dark",f'<div class="split"><h2 class="title">{_("What every product shares.","Ce que partagent tous les produits.","ما تشترك فيه كل المنتجات.")}</h2>{lines(pr,"pair")}</div>'),src=path_,css=("inner",))
def downloads():
    _=C._; m=old("/downloads/"); hd=m.one("h1"); lead=next(p for p in m.all("p.lead"))
    seg=lambda k,lab,o:f'<div class="fs"><span id="l-{k}">{lab}</span><div class="seg" role="group" aria-labelledby="l-{k}" data-k="{k}">'+"".join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if v=="all" else "false"}">{t}</button>' for v,t in o)+"</div></div>"
    al=_("All","Tous","الكل"); n=len(APPS)
    finder=f'''<form id="finder" role="search" onsubmit="return false"><div class="fq"><label for="q">{_("Find an app","Trouver une application","ابحث عن تطبيق")}</label><div>{ICON["search"]}<input id="q" type="search" autocomplete="off" placeholder="{_("Name or what it does","Nom ou fonction","الاسم أو الوظيفة")}"></div></div>{seg("dev",_("Your device","Votre appareil","جهازك"),[("all",al),("tv","TV"),("mobile",_("Phone","Téléphone","هاتف")),("pc","Windows")])}{seg("src",_("Download from","Télécharger depuis","التنزيل من"),[("all",al),("play","Google Play"),("apk","APK"),("pc","Windows ZIP")])}<p id="count" aria-live="polite">{_(f"{n} apps",f"{n} applications",f"{n} تطبيقًا")}</p></form>'''
    g=""
    for k,ids in FAMILY.items():
        r=""
        for i in ids:
            a=APPS[i]; kd=kind(a); find=" ".join([a["name"],a["description"][C.L],a["description"]["en"],source(a),plat(a),a["category"][C.L] if isinstance(a["category"],dict) else a["category"]])
            fc=[(_("Version","Version","الإصدار"),f'<bdi>{a["version"]}</bdi>')] if a["version"] else []; fc+=[(_("Works on","Fonctionne sur","يعمل على"),plat(a))]
            if a["downloaderCode"]: fc.append((_("Downloader code","Code Downloader","رمز Downloader"),f'<bdi class="dcodei">{a["downloaderCode"]}</bdi>'))
            x=""
            if a["releaseUrl"]:
                t=_("Verify the file","Vérifier le fichier","التحقق من الملف"); x=f'<details class="vf"><summary>{t}</summary><p>{_("File","Fichier","الملف")}: <bdi class="id">{a["downloadUrl"].rsplit("/",1)[1]}</bdi></p>{sha(a["sha256"],"SHA-256")}<p>{go(a["releaseUrl"],_("Release notes on GitHub","Notes de version sur GitHub","ملاحظات الإصدار على GitHub"))}</p></details>'
            r+=f'<li class="dl" id="app-{i}" data-dev="{"tv" if k=="soon" else k}" data-src="{kd}" data-find="{escape(find)}">{icon(a,64)}<div class="dm"><h3>{name(a)}</h3><p>{desc(a)}</p>{f"<p class=warn>{note(a)}</p>" if note(a) else ""}{x}</div><dl>{"".join(f"<div><dt>{q}</dt><dd>{v}</dd></div>" for q,v in fc)}</dl><div class="da">{status(a) if link(a) else ""}{btn(a,"sm")}{more(a)}</div></li>'
        g+=f'<section class="dlg" id="d-{k}"><h2 class="gh">{STAR}{famname(k)}</h2><ul>{r}</ul></section>'
    none=f'<div id="none" hidden><p>{_("No app matches. Try another word or show everything.","Aucune application ne correspond. Essayez un autre mot ou affichez tout.","لا يوجد تطبيق مطابق. جرّب كلمة أخرى أو اعرض كل التطبيقات.")}</p><button type="button" class="btn sm" id="reset">{_("Show all apps","Tout afficher","اعرض كل التطبيقات")}</button></div>'
    st=APPS["secreto-tv-store"]
    how=[("play","Google Play",_("Open the listing on your TV or in a browser signed in with the same Google account. Updates arrive through Google Play.","Ouvrez la fiche sur votre TV ou dans un navigateur connecté au même compte Google. Les mises à jour arrivent par Google Play.","افتح صفحة التطبيق على تلفازك أو في متصفح مسجل بحساب Google نفسه. وتصل التحديثات عبر Google Play.")),
     ("apk","APK",_("An Android file hosted on official GitHub Releases. Android asks you to allow the installation. Compare the SHA-256 if you want to verify the file.","Un fichier Android hébergé sur les GitHub Releases officielles. Android demande d’autoriser l’installation. Comparez le SHA-256 pour vérifier le fichier.","ملف Android مستضاف على GitHub Releases الرسمية. يطلب Android السماح بالتثبيت. ويمكنك مقارنة قيمة SHA-256 للتحقق من الملف.")),
     ("pc","Windows ZIP",_("A ZIP archive for PC, hosted on official GitHub Releases. It does not run on Android TV. Read the caution on the SecretoBoot page before you start.","Une archive ZIP pour PC, hébergée sur les GitHub Releases officielles. Elle ne fonctionne pas sur Android TV. Lisez les précautions de la page SecretoBoot avant de commencer.","ملف ZIP للحاسوب مستضاف على GitHub Releases الرسمية. وهو لا يعمل على Android TV. اقرأ التنبيهات في صفحة SecretoBoot قبل البدء."))]
    ways="".join(f'<li>{ICON[k]}<h3>{t}</h3><p>{p}</p></li>' for k,t,p in how)
    dc=f'<div class="dcbox on-dark deep"><div><h2 class="title">{_("Typing on a TV? Use a code.","Sur la TV, utilisez un code.","على التلفاز، استخدم الرمز.")}</h2><p>{_("Open the Downloader app and enter this code for Secreto TV Store.","Ouvrez l’application Downloader et saisissez ce code pour Secreto TV Store.","افتح تطبيق Downloader وأدخل هذا الرمز لتثبيت Secreto TV Store.")}</p></div>{code(st["downloaderCode"])}</div>'
    fq=faq(m.all("details")); D=m.one("#documentation"); vs=m.one("div.version-strip"); pf=m.one("div.platform-panel"); sc=next(s for s in m.all("section") if "security-download" in s.a.get("class",""))
    doc_=f'<ul class="doclinks">'+"".join(f'<li><a href="{a.a["href"]}"><strong>{a.one("strong").html()}</strong><span>{a.one("span").html()}</span></a></li>' for a in D.all("a") if a.all("strong"))+f'<li><a href="/press/#brand-assets"><strong>{_("Brand assets","Éléments de marque","هوية العلامة")}</strong><span>{_("Logos and identity files","Logos et fichiers d’identité","الشعارات وملفات الهوية")}</span></a></li></ul>'
    doc_=doc_.replace('href="/press/#','href="'+u("/press/")+'#')
    hist="".join(f"<li><h3>{x.one('span').html()}</h3><p>{x.one('strong').html()}</p></li>" for x in vs.all("article"))
    safe=f'<div class="halves"><div><h2 class="title">{sc.one("h2").html()}</h2><p class="para">{sc.one("p.lead").html()}</p>{ticks([re.sub("^✓ *","",x.html()) for x in sc.one("div.security-checks").all("span")])}</div><div><h2 class="title">{pf.one("h2").html()}</h2><p class="para">{pf.one("p.lead").html()}</p><p class="tags">{"".join(f"<span>{x.html()}</span>" for x in pf.one("div.platform-tags").all("span"))}</p></div></div>'
    rel=m.one("#releases"); rl=lines(pairs([x for x in rel.all("article") if x.all("h3")]),"two")
    b=f'<section class="band on-dark dband"><i class="relief" aria-hidden="true"></i><div class="wrap">{crumbs((_("Downloads","Téléchargements","التنزيلات"),None))}<h1 class="title">{hd.html()}</h1><p class="lead">{lead.html()}</p></div></section><div class="fbar"><div class="wrap">{finder}</div></div>'
    b+=sec("ivory dlpage",g+none+dc,"applications")+sec("white",h2(_("Three official sources.","Trois sources officielles.","ثلاثة مصادر رسمية."))+f'<ul class="ways">{ways}</ul>')+sec("ivory",f'<div class="split"><h2 class="title">{rel.one("h2").html()}</h2><div>{rl}<ul class="lines pair vh">{hist}</ul></div></div>',"releases")+sec("green on-dark",safe)+sec("white",f'<div class="split"><h2 class="title">{_("Download questions","Questions sur les téléchargements","أسئلة حول التنزيل")}</h2>{fq}</div>')+sec("ivory",f'<div class="split"><h2 class="title">{D.one("h2").html()}</h2>{doc_}</div>',"documentation")
    return doc("/downloads/",b,src="/downloads/",css=("inner",))
